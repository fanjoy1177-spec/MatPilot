# 材策 MatPilot 接入与使用指南

**Windows 10 / 11 x64 首次体验，请从[项目首页](../README.md#quickstart)复制整段提示词。** 首次安装需要联网。客户端可能逐次请求文件、命令和插件安装权限，安装期间请保持对话打开。对话费用取决于账户，请勿在对话中发送密钥。

[插件开关截图](#enable-plugin) · [检查连接](#verify) · [环境准备好后如何安装](#local-bundle) · [失败恢复](#retry) · [原版插件](#original) · [手动连接 Python](#manual) · [真实计算](#mattergen) · [手动安装图解](MatPilot-guide.pdf)

## Windows 对话接入

从 [DeepSeek Harness 官网](https://www.deepseek.com/harness/)安装桌面端。插件声明支持 `>=0.2.1-rc.2 <0.3.0`。配置模型账户，确认普通对话正常后切换到「创造模式」（Creator）。[插件管理工具](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/boot/plugin-manager/README.zh.md)的可用性取决于客户端版本和当前模式。若客户端没有本地终端和插件管理能力，普通聊天无法替你完成本机安装。

在电脑上选一个可写的工作目录，复制首页提示词发送。首次安装按以下顺序进行。若已经装过材策，提示词会要求先核对已有连接，保留已有配置。

| 阶段 | 能看到的结果 |
|---|---|
| 获取启动包 | 从 jsDelivr 获取，失败后可改用 GitHub API。校验通过后才解压。 |
| 准备本机演示 | 安装独立的 Python 3.12.10 和 67 个固定版本依赖，首次下载可能需要几分钟或更久。验证 Python 核心及 12 个工具。 |
| 生成本机插件 | 输出 `demo_ready_for_harness_install` 和 `bundle_path`，本机连接路径已填好。 |
| 加入 Harness | 客户端安装本机 TGZ 后，对照下图检查插件开关。 |
| 核对连接 | 在 Harness 对话里实际调用 `get_capabilities`，核对[三项返回值](#verify)。 |

<a name="enable-plugin"></a>

### 在哪里打开插件

点击 DeepSeek Harness 侧边栏的 **插件**，在 **已安装插件** 下找到带绿色图标的 **材策 MatPilot**。开关在这一行最右侧。

![材策 MatPilot 已启用，右端开关中的白色圆点位于右侧](images/native-plugin-card.png)

- **圆点在右侧**，如上图，插件已启用。直接[检查连接](#verify)，无需再点。
- **圆点在左侧**，点击一次开关，等圆点移到右侧。若提示重启，重启客户端后再检查连接。
- **没有材策卡片**，若已得到 `bundle_path`，请[添加本机插件包](#local-bundle)。若尚未得到路径，请先[检查安装进度](#retry)。

<a name="plugin-detail"></a>

#### 已经进入材策详情页？

看右上角 **「卸载」右边的开关**。它和列表中的开关控制同一个插件，在任一处启用一次即可。

![DeepSeek Harness 左侧选中插件，材策详情页右上角的开关已打开](images/harness-plugin-switch.png)

图中插件为 dev14，当前安装包为 dev12。两者的开关位置相同，看到 dev12 无需升级。

如果图片未显示，可打开备用图查看[插件列表](https://cdn.jsdelivr.net/gh/fanjoy1177-spec/MatPilot@6a156ed7d294acfa0adc5514094654e105533d29/docs/images/native-plugin-card.png)或[插件详情页](https://cdn.jsdelivr.net/gh/fanjoy1177-spec/MatPilot@71eed03620cff129b3b3a4533400beae6a257900/docs/images/harness-plugin-switch.png)。

<a name="verify"></a>

### 怎样知道已经接好

```text
请实际调用材策 get_capabilities，显示核心版本、backend，以及模型 availability 中的 real_compute_enabled。不要提交任务。
```

| 检查项 | 演示环境应返回 |
|---|---|
| version | `0.2.0.dev14` |
| backend | `demo` |
| real_compute_enabled | `false` |

核心 dev14 与插件 dev12 是配套版本。首次体验无需显卡、WSL2 或 MatterGen 权重。成功后可直接[用固定样本出报告](../README.md#first-report)。

<a name="local-bundle"></a>

### 环境已准备，但客户端没有自动完成安装

1. 让客户端显示本次成功输出的 `bundle_path`。默认路径在 `%LOCALAPPDATA%\MatPilot\demo-14-12-v1` 内，文件名为 `dsh-matpilot-0.2.0-dev.12-local.tgz`。请保留此目录。
2. 在 Harness 打开「插件 → 添加插件」，粘贴这个文件的完整路径，安装并启用。无需再下载或解压 TGZ。
3. 对照[插件开关截图](#enable-plugin)确认材策已启用。按客户端提示重启或新建会话，再[核对连接](#verify)。

若已装过其他版本，先核对现有版本及配置。请勿自动卸载、替换已有连接或重复注册工具。需要使用刚准备的演示环境时，在插件详情取消托管环境优先选项，按本次输出的 `python` 和 `config` 填写两个路径并保存。具体字段见[已有环境手动连接](desktop_setup.md#已有环境手动连接)。

<a name="retry"></a>

### 失败恢复

| 卡在哪里 | 下一步 |
|---|---|
| 没有插件管理工具 | 确认是 Harness 桌面端，切到创造模式。若只有终端工具，等待环境准备完成，再用上面的本机包添加插件。 |
| 下载超时 | 让客户端尝试提示词中的备用接口。若两个站点都不可达，可从其他电脑转交[启动 ZIP](https://cdn.jsdelivr.net/gh/fanjoy1177-spec/MatPilot@483dc143ff522c81722f896868fb94db576761c1/releases/harness/MatPilot-Windows-demo.zip)，检查下方 SHA256 后解压、运行 `setup.cmd`。 |
| 下载到网页或校验不符 | 停止执行，核对下载来源。GitHub API 返回 JSON 时，只将其中的 `content` 按 Base64 解码后保存为 ZIP。 |
| Python 或依赖下载失败 | 检查 NuGet、PyPI 或备用镜像的网络连接。恢复后在原解压目录重跑 `setup.cmd`，保留已安装依赖与缓存。若仍在运行，请等待。 |
| 提示版本不兼容 | 保留错误信息，核对 Harness 版本和插件声明的范围，不跳过版本检查。 |
| 只有部署工具，没有核心工具 | 查看本次安装状态，检查本机插件是否启用、Python 路径及配置文件是否存在。若提示需要重启，重启客户端再查询。 |

如果对话超时，先发送下面这句话，避免重复下载或同时运行两次安装。

```text
请检查上次材策演示安装进程和日志。若仍在运行，继续等待。若已中断，请说明失败阶段。
若已准备好环境，请核对本次结果、插件状态和实际连接，只继续未完成的步骤，不覆盖已有插件。
```

启动包 SHA256 为 `52e403cd53a3f0acbfac222b66fc917d4b3222c99ee7589bc8affd0b8448f470`。建议预留 2 GiB 空间。下载依赖需要能访问 NuGet，以及 PyPI 或阿里云的 PyPI 镜像。

原生演示环境独立于 WSL2 托管环境，默认放在当前用户的本地应用数据目录。安装脚本只在本机插件副本中预填连接参数，不改写用户的 Harness 配置。实际安装由客户端执行。本机副本和日志可能包含本机目录，转交给他人时请使用公共启动包。详见[启动包实现](../scripts/windows-demo/)。

---

<a name="original"></a>

## 1　手动安装原版插件

下文适用于使用原版插件、已有 Python 环境或需要 Linux / WSL2 托管部署的用户。完成上方对话接入后可以跳过这部分。

[下载材策插件 TGZ](https://cdn.jsdelivr.net/gh/fanjoy1177-spec/MatPilot@b1724353a0c6522dd61574756d62dab5f00ce8aa/releases/harness/0.2.0-dev.12/dsh-matpilot-0.2.0-dev.12.tgz)　·　[核对 SHA256](https://github.com/fanjoy1177-spec/MatPilot/blob/b1724353a0c6522dd61574756d62dab5f00ce8aa/releases/harness/0.2.0-dev.12/SHA256SUMS.txt)　·　[备用下载目录](https://github.com/fanjoy1177-spec/MatPilot/tree/b1724353a0c6522dd61574756d62dab5f00ce8aa/releases/harness/0.2.0-dev.12/)

保留文件 dsh-matpilot-0.2.0-dev.12.tgz，无需解压。将文件放在固定目录，右键选择「复制文件地址」，粘贴时去掉两端引号。

### 在桌面端添加并启用

在 Harness 打开「插件 → 添加插件」，粘贴完整文件路径，点击安装并启用。例如下载到 D 盘时，路径可能如下。

```text
D:\MatPilot\dsh-matpilot-0.2.0-dev.12.tgz
```

对照[插件开关截图](#enable-plugin)，确认「已安装插件」里的材策已启用。此时可以检查环境，还需要连接 Python 核心才能处理材料任务。

> 有 WSL2 或 Linux 的用户继续第 2 节。已有 Python 环境可[手动连接](#manual)。

## 2　从第一条对话到第一份报告

下面每个文本框单独发送。等上一步返回，再继续下一步。已手动连接演示环境的用户直接从第 2 步开始。

### 1　自动准备演示环境

需要联网和 Linux x86_64，Windows 通过 WSL2 运行，默认发行版为 Ubuntu。新演示环境至少预留 2 GiB，Windows 系统盘也要有空间。无需预装 Python。请保持插件的托管环境优先选项开启。

```text
请调用材策的环境检查和安装规划工具，两次都明确指定 mode=demo。列出阻塞项、安装位置和下载内容。只做计划，不安装，不生成材料。
```

如有阻塞项，先按[故障说明](#manual)处理。确认计划写明 demo，安装位置合适后再发送。

```text
我确认这个 demo 计划，请安装并返回任务编号。查询进度，等安装完成且 MCP 验证通过后，激活这个环境，保持真实计算关闭。
```

### 2　新建对话，核对连接

```text
实际调用 get_capabilities，显示核心版本、后端和真实计算开关。若调用失败，请原样说明，先不要提交任务。
```

> 应看到版本 0.2.0.dev14、backend 为 demo、real_compute_enabled 为 false。若只能看到安装工具，请先确认已激活环境。

### 3　准备并执行一次演示

```text
只用 demo。以 Na-Cl 为元素体系，准备 2 个固定样本，每批 1 个。请展示方案编号、后端和数量，等我确认。
```

核对方案后再发送下一句。

```text
确认执行刚才的 demo 方案。请返回任务编号，查询至结束，检查组成和重复结构，生成报告并列出 CIF、报告和证据文件的实际路径。
```

> 打开报告核对任务编号、样本来源和去重结果。固定样本可重复，文件数与独立结构数可能不同。到这里已完成演示。

<a name="manual"></a>

## 3　手动连接 Windows 本机 Python

可以用本机 Python 连接固定演示。此路径需要 Python 3.10 或以上和联网安装依赖。已装好材策核心的用户直接填写连接表单。

### 1　准备独立的 Python 环境

[下载配套源码 ZIP](https://github.com/fanjoy1177-spec/MatPilot/archive/b1724353a0c6522dd61574756d62dab5f00ce8aa.zip)，解压到固定目录。打开包含 pyproject.toml 和 examples 的目录，在地址栏输入 powershell 并回车。逐行运行，遇到错误先停止。

```text
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m matpilot --config examples/config.demo.json demo
(Resolve-Path .\.venv\Scripts\python.exe).Path
(Resolve-Path .\examples\config.demo.json).Path
```

最后两行分别输出要填写的完整路径。终端演示成功后，继续在 Harness 中检查连接。

### 2　填写材策插件设置

打开「已安装插件 → 材策 MatPilot」，取消「优先使用已验证并激活的托管环境」。将第一个路径填入 Python 可执行文件，第二个填入 MatPilot 配置文件。普通安装的独立安装目录留空，保存后回到第 2 节第 2 步。

已有环境请填写该环境实际使用的 Python 和配置路径。若要运行第 2 节的演示，务必选择 demo 配置。详见[桌面接入说明](desktop_setup.md)。

### 3　遇到问题时

**找不到插件**　检查是否使用 Harness 桌面端，文件路径是否指向完整的 .tgz，开关是否开启。

**提示缺少 WSL 或 GPU**　没有 WSL2 可用本节方法。只想演示却被要求显卡时，重新明确指定 demo。

**安装中断**　发送「查询上次材策安装任务和失败原因。已中断且问题已解决时，恢复原任务。」仍在运行时无需重复启动。

**版本不符或找不到工具**　核对托管优先选项和实际连接路径，停用再启用插件，另开对话重新查询。求助时附系统、版本、失败步骤和脱敏报错。

<a name="mattergen"></a>

## 4　用 MatterGen 生成一个候选

完成固定样本演示的用户可到此结束。真实生成需要另行下载模型依赖和权重，并在授权后使用 GPU。Windows 本机演示的连接设置保持不变，直到新的托管环境通过验证。

### 1　为真实计算单独准备环境

需要 Linux x86_64 或 Windows WSL2，Linux 内可访问 NVIDIA GPU。新环境至少预留 12 GiB，Windows 系统盘也要检查。该值是安装检查下限，实际任务可能需要更多空间。

```text
请用 mode=mattergen 检查材策环境并准备安装计划。列出 GPU、空间、下载来源和阻塞项。保留原环境，先不安装。
```

确认条件满足、目录和下载内容合适后，再发送下一句。

```text
确认这个 MatterGen 安装计划，请开始安装并返回任务编号。查询进度，报告依赖、权重、CUDA 和 MCP 检查结果。先不生成。
```

### 2　单独授权一次 GPU 验证

```text
仅授权这一次单候选 GPU 验证。请返回验证任务编号、生成状态和实际输出位置。失败时说明原因，不追加采样。
```

验证成功后，若希望继续真实计算，勾选插件中的托管环境优先选项并保存，再发送下一句。

```text
请使用刚才通过单候选验证的任务编号激活该环境，启用真实计算。重新查询核心版本、后端和开关，先不提交正式任务。
```

### 3　按研究问题准备正式任务

```text
请为 Fe-Ni-O 体系准备 4 个候选，不固定元素配比。先展示条件、采样预算和计划编号，等我确认。
```

核对后可发送「确认执行该计划。结束后请核验结构、去重，说明推荐与排除理由，并返回 CIF 和报告路径。」若任务未结束，用原编号查询进度。

> 采样数量不保证有效结构数量。候选通过基础检查，也不能直接推断稳定性、可合成性或催化性能。

[部署与恢复](deployment.md)　·　[候选推荐](candidate_recommendation.md)　·　[项目首页](../README.md)
