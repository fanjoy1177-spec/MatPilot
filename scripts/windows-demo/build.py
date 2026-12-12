"""Rebuild the small, self-contained bootstrap kit from tracked files."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZipInfo, ZIP_STORED

here = Path(__file__).resolve().parent
release = here.parents[1] / 'releases' / 'harness' / '0.2.0-dev.12'
out = release.parent / 'MatPilot-Windows-demo.zip'
bundle = (release / 'dsh-matpilot-0.2.0-dev.12.tgz').read_bytes()
assert sha256(bundle).hexdigest() == '9dd5866149841f538044ddf1cf915c1e8e813ba20d645128be5d2cab04fcc746'
with ZipFile(out, 'w', compression=ZIP_STORED) as z:
    for name in ['setup.cmd', 'prepare.py', 'requirements.txt', 'original.tgz']:
        if name == 'original.tgz':
            data = bundle
        else:
            data = (here / name).read_bytes().replace(b'\r\n', b'\n')
            if name.endswith('.cmd'):
                data = data.replace(b'\n', b'\r\n')
        info = ZipInfo(name)
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        z.writestr(info, data)
print(sha256(out.read_bytes()).hexdigest(), out.name)
