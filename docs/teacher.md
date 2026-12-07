# 材策 MatPilot 接入与使用指南

[下载四页 PDF](https://github.com/fanjoy1177-spec/MatPilot/raw/refs/heads/main/docs/MatPilot-guide.pdf) · [返回首页](../README.md)

适用版本为插件 0.2.0-dev.12 和核心 0.2.0.dev14。下方对话框可逐条复制。

## 1　先在 Harness 里找到「材策」

第一次使用，建议先用固定的 NaCl 样本走通流程。看到结构文件和报告后，再决定是否配置真实计算。演示不需要显卡或 MatterGen。

### 1　准备桌面端

打开 [DeepSeek 官方下载页](https://deepseek.com/download/)，选择页面上方的 DeepSeek Harness 桌面端。安装后配置自己的模型账户，先确认普通对话可用。对话可能产生账户费用，密钥只在宿主中配置。

本指南以 Windows 为例。插件声明支持 Harness 0.2.1-rc.2 至 0.3.0 之前的版本。若看不到插件菜单，请先核对产品名称与版本。

### 2　下载一个文件

[下载材策插件 TGZ](https://raw.githubusercontent.com/fanjoy1177-spec/MatPilot/b1724353a0c6522dd61574756d62dab5f00ce8aa/releases/harness/0.2.0-dev.12/dsh-matpilot-0.2.0-dev.12.tgz)　·　[核对 SHA256](https://github.com/fanjoy1177-spec/MatPilot/blob/b1724353a0c6522dd61574756d62dab5f00ce8aa/releases/harness/0.2.0-dev.12/SHA256SUMS.txt)　·　[备用下载目录](https://github.com/fanjoy1177-spec/MatPilot/tree/b1724353a0c6522dd61574756d62dab5f00ce8aa/releases/harness/0.2.0-dev.12/)

保留文件 dsh-matpilot-0.2.0-dev.12.tgz，无需解压。若打开文件预览，点 Download raw file。将文件放在固定目录，右键选择「复制文件地址」，粘贴时去掉两端引号。

### 3　添加并启用

在 Harness 打开「插件 → 添加插件」，粘贴完整文件路径，点击安装并启用。例如下载到 D 盘时，路径可能如下。

```text
D:\MatPilot\dsh-matpilot-0.2.0-dev.12.tgz
```

![已安装插件中的材策卡片](images/native-plugin-card.png)

在「已安装插件」找到上图卡片，打开右侧开关。此时可以检查环境，还需要连接 Python 核心才能处理材料任务。

> 有 WSL2 或 Linux 的用户继续第 2 页。Windows 没有 WSL2 或已有 Python 环境，先看第 3 页。只做演示时可以跳过第 4 页。

## 2　从第一条对话到第一份报告

下面每个文本框单独发送。等上一步返回，再继续下一步。已手动连接演示环境的用户直接从第 2 步开始。

### 1　自动准备演示环境

需要联网和 Linux x86_64，Windows 通过 WSL2 运行，默认发行版为 Ubuntu。新演示环境至少预留 2 GiB，Windows 系统盘也要有空间。无需预装 Python。请保持插件的托管环境优先选项开启。

```text
请调用材策的环境检查和安装规划工具，两次都明确指定 mode=demo。列出阻塞项、安装位置和下载内容。只做计划，不安装，不生成材料。
```

如有阻塞项，先按第 3 页处理。确认计划写明 demo，安装位置合适后再发送。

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

## 3　Windows 没有 WSL2 怎么办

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

打开「已安装插件 → 材策 MatPilot」，取消「优先使用已验证并激活的托管环境」。将第一个路径填入 Python 可执行文件，第二个填入 MatPilot 配置文件。普通安装的独立安装目录留空，保存后回到第 2 页第 2 步。

已有环境请填写该环境实际使用的 Python 和配置路径。若要运行第 2 页的演示，务必选择 demo 配置。详见[桌面接入说明](https://github.com/fanjoy1177-spec/MatPilot/blob/main/docs/desktop_setup.md)。

### 3　遇到问题时

**找不到插件**　检查是否使用 Harness 桌面端，文件路径是否指向完整的 .tgz，开关是否开启。

**提示缺少 WSL 或 GPU**　没有 WSL2 可用本页方法。只想演示却被要求显卡时，重新明确指定 demo。

**安装中断**　发送「查询上次材策安装任务和失败原因。已中断且问题已解决时，恢复原任务。」仍在运行时无需重复启动。

**版本不符或找不到工具**　核对托管优先选项和实际连接路径，停用再启用插件，另开对话重新查询。求助时附系统、版本、失败步骤和脱敏报错。

<a name="mattergen"></a>

## 4　用 MatterGen 生成一个候选

这一页会下载模型依赖和权重，并在授权后使用 GPU。只需查看演示的用户可以到此结束。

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

[部署与恢复](https://github.com/fanjoy1177-spec/MatPilot/blob/main/docs/deployment.md)　·　[候选推荐](https://github.com/fanjoy1177-spec/MatPilot/blob/main/docs/candidate_recommendation.md)　·　[项目首页](https://github.com/fanjoy1177-spec/MatPilot)
