"""Prepare and verify a local MatPilot demo. Never writes a Harness profile."""
import io, json, sys, tarfile, hashlib, subprocess, os, msvcrt
from pathlib import Path
kit = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve()
if Path(sys.executable).resolve() != root/'tools'/'python.exe':
    raise SystemExit('Run setup.cmd to use the private interpreter.')
guard = (root/'setup.lock').open('a+b')
msvcrt.locking(guard.fileno(), msvcrt.LK_NBLCK, 1)
archive = kit/'original.tgz'
if hashlib.sha256(archive.read_bytes()).hexdigest() != '9dd5866149841f538044ddf1cf915c1e8e813ba20d645128be5d2cab04fcc746':
    raise SystemExit('Invalid MatPilot bundle checksum. Obtain the original kit again.')
core = 'matpilot_core-0.2.0.dev14-py3-none-any.whl'
config = root / 'config.json'
target = root / 'dsh-matpilot-0.2.0-dev.12-local.tgz'
def store(path,data):
    tmp = path.with_suffix(path.suffix + '.part')
    tmp.write_bytes(data)
    os.replace(tmp,path)
def fetch(tar,name):
    return tar.extractfile('package/' + name).read()

with tarfile.open(archive) as src:
    wheel = fetch(src,'deployment/assets/'+core)
    assert hashlib.sha256(wheel).hexdigest()=='30a919820732c7b57917afcf0677d1e4cd91c0423c9dd414dbea420122f79a48'
    store(root/core,wheel)
    (root/'input').mkdir(exist_ok=True)
    for name in ('verify.py','recipe.json'):
        store(root/'input'/name,fetch(src,'deployment/'+name))

def pip(*args):
    return subprocess.run([sys.executable,'-I','-X','utf8','-m','pip','--isolated',
        '--disable-pip-version-check','--no-input',*args],cwd=root).returncode
for index in ('https://pypi.org/simple','https://mirrors.aliyun.com/pypi/simple/'):
    if not pip('install','--only-binary=:all:','--require-hashes','--no-warn-script-location',
               '--cache-dir',str(root/'pip-cache'),'--timeout','20','--retries','1',
               '--index-url',index,'-r',str(kit/'requirements.txt')):
        break
else:
    raise SystemExit('Failed to install pinned Windows wheels. Check network and retry setup.cmd.')
if pip('install','--no-deps','--no-index','--no-warn-script-location',str(root/core)) or pip('check'):
    raise SystemExit('Core installation or dependency check failed.')

demo = dict(backend='demo', real_compute_enabled=False, data_dir=str(root/'demo-data'), max_samples=4)
if config.exists() and json.loads(config.read_text(encoding='utf8')) != demo:
    raise RuntimeError('Your demo config changed. Keep it and pass an empty target directory to setup.cmd.')
store(config,json.dumps(demo,ensure_ascii=False).encode())
def run(*args):
    output = subprocess.check_output([sys.executable,'-I','-X','utf8',*args],cwd=root,timeout=150)
    return json.loads(output.decode('utf8'))
check = run('input/verify.py','check',str(root),'demo','false')
assert check['mcp'] and check['tool_count']==12 and check['capabilities_version']=='0.2.0.dev14' and check['backend']=='demo'
caps = run('-m','matpilot','--config',str(config),'capabilities')
assert caps['backend']=='demo' and all(m['availability']['real_compute_enabled'] is False for m in caps['models'])
settings = dict(pythonExecutable=sys.executable,configPath=str(config),useManagedEnvironment=False)
with tarfile.open(archive) as src, tarfile.open(root/'bundle.part','w:gz') as dst:
    original = {}
    for entry in src:
        if not entry.isfile(): raise ValueError(entry.name)
        payload = src.extractfile(entry).read()
        original[entry.name] = payload
        if entry.name=='package/cordis.patch.yml':
            assert payload.count(b'config: {}')==1
            payload=payload.replace(b'config: {}',b'config: '+json.dumps(settings,ensure_ascii=True).encode())
        entry.size=len(payload)
        dst.addfile(entry,io.BytesIO(payload))
with tarfile.open(root/'bundle.part') as built:
    items={entry.name:built.extractfile(entry).read() for entry in built}
assert original.keys()==items.keys()
assert {k for k in items if items[k]!=original[k]}=={'package/cordis.patch.yml'}
if target.exists():
    with tarfile.open(target) as existing:
        if {e.name:existing.extractfile(e).read() for e in existing}!=items:
            raise RuntimeError('Existing local bundle differs. Pass a new, empty target directory to setup.cmd.')
    (root/'bundle.part').unlink()
else:
    os.replace(root/'bundle.part',target)
result = dict(status='demo_ready_for_harness_install',bundle_path=str(target),local_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),python=sys.executable,config=str(config),real_compute_enabled=False,**check)
store(root/'ready.json',json.dumps(result,ensure_ascii=False,indent=2).encode())
print(json.dumps(result))
