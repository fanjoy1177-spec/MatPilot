# 材策 MatPilot

用 DeepSeek Harness 检查材料任务、核验候选晶体，导出 CIF 文件和报告。

<a name="quickstart"></a>

## 一段提示词接入 DeepSeek Harness

**不用手动下载插件，无需预装 Python 或 WSL2，也不需要显卡。** 适用于 Windows 10 / 11 x64 首次体验，需联网。已有材策环境请先[检查连接](#check)。

1. 安装 [DeepSeek Harness 桌面端](https://www.deepseek.com/harness/)，配置自己的模型账户，确认能正常对话。密钥只填在客户端设置里。
2. 新建会话，选择「创造模式」（Creator），打开可写的工作目录。点击下方代码框右上角的复制按钮，粘贴到对话框并发送。
3. 按客户端提示授权。安装完成后，对照[插件开关截图](#enable-plugin)确认已启用，再[检查连接](#check)。

```text
请在 Windows x64 上安装材策 MatPilot，只准备固定样本 demo，不启用真实计算。
先用 plugin_manager 执行 list_bundles。若已有 dsh-matpilot，只检查连接，不覆盖。
按客户端要求申请授权。若无终端请停止。若只有终端，完成环境准备后给我本机插件路径。
在新的工作子目录下载 ZIP，文件保存在本地，不在对话中输出文件内容。首选
https://cdn.jsdelivr.net/gh/fanjoy1177-spec/MatPilot@483dc143ff522c81722f896868fb94db576761c1/releases/harness/MatPilot-Windows-demo.zip
下载失败改用下方接口，将 JSON 中的 content 按 Base64 解码保存为 ZIP
https://api.github.com/repos/fanjoy1177-spec/MatPilot/git/blobs/6a2406605f4838fd9d0b556b900270287d92a80f
解压前核对 ZIP 的 SHA256，不一致就停止
52e403cd53a3f0acbfac222b66fc917d4b3222c99ee7589bc8affd0b8448f470
解压到新目录，运行其中的 setup.cmd，在当前用户的 LocalAppData 准备环境。
安装可能耗时数分钟，请持续查看进度，不要重复启动。
仅当退出码为 0 且输出 demo_ready_for_harness_install 时，
才用 plugin_manager 执行 install_bundle，target 填 bundle_path 的完整路径，enabled=true。
最后实际调用材策 get_capabilities，报告核心版本、backend 和 real_compute_enabled。
若需重启，请告诉我重启后的验证方法。失败时报告卡在哪一步，不绕过检查或手改配置。
```

<a name="enable-plugin"></a>

### 打开「材策 MatPilot」插件

在 DeepSeek Harness 侧边栏点击 **插件**，在 **已安装插件** 中找到 **材策 MatPilot**。看这一行最右侧的开关。

![已安装插件中的材策 MatPilot，最右侧开关的圆点在右边，表示已启用](docs/images/native-plugin-card.png)

**圆点在右侧**表示已启用，和上图一样就不用再点。圆点在左侧时，点击开关一次。若客户端提示重启，重启后再检查连接。

[查看插件详情页](docs/teacher.md#plugin-detail) · [找不到材策卡片](docs/teacher.md#local-bundle) · [图片加载失败时查看备用图](https://cdn.jsdelivr.net/gh/fanjoy1177-spec/MatPilot@6a156ed7d294acfa0adc5514094654e105533d29/docs/images/native-plugin-card.png)

<a name="check"></a>

### 如何确认已接通

看到 **核心 0.2.0.dev14、后端 demo、真实计算关闭（`false`）**，才说明当前对话已连到演示环境。若刚重启或会话里还没出现工具，新建对话发送下面一句。

```text
请实际调用材策 get_capabilities，告诉我核心版本、backend 和模型可用性中的 real_compute_enabled。若工具不可用，请明确告知。
```

<a name="first-report"></a>

### 拿到第一份报告

```text
仅在 backend=demo 且真实计算关闭时，准备 Na-Cl 体系的 2 个固定样本，展示任务方案和采样数量，等我确认。
```

确认数量、后端无误，再发送下一句。

```text
确认执行刚才的演示方案。请跟踪至结束，检查组成和重复结构，生成报告，列出 CIF 和报告的实际路径。
```

固定样本演示可得到 2 个 CIF，去重后为 1 个独立结构。[用 MatterGen 生成新候选](docs/teacher.md#mattergen)需要另配模型环境和 GPU，并单独授权。

### 如果某一步卡住

| 看到的情况 | 处理方法 |
|---|---|
| 权限提示或没有插件管理工具 | 确认使用的是 Harness 桌面端，切换创造模式并按提示授权。普通网页对话无法安装本地插件。 |
| 旧下载链接打不开 | 上方提示词使用 jsDelivr 和 GitHub API，避开 GitHub Raw。两者都不通时可让他人转交[同一启动包](releases/harness/MatPilot-Windows-demo.zip)。 |
| 环境已就绪，但没有材策工具 | 先检查插件是否已启用。若客户端不支持对话安装，按[接入指南](docs/teacher.md#local-bundle)选用本机已经生成的插件包。 |
| 下载依赖中断、版本不兼容 | 参照[安装与恢复](docs/teacher.md#retry)。保留现有目录和报错，无需重复创建环境。 |
| 想用真实 GPU 计算或已有环境 | [部署 MatterGen](docs/teacher.md#mattergen) · [连接已有环境](docs/desktop_setup.md#已有环境手动连接) |

[完整接入指南](docs/teacher.md) · [手动安装图解（PDF）](docs/MatPilot-guide.pdf) · [启动包源码与校验](scripts/windows-demo/) · [候选推荐](docs/candidate_recommendation.md) · [公开复现](benchmarks/ranking100/)

<details>
<summary><strong>研究与开发资料　｜　项目介绍、12 个工具、源码安装、测试及许可证</strong></summary>

## 项目介绍

**让材料研究需求成为可检查、可执行、可追溯的任务。**

MatPilot 是 DeepSeek Harness 的材料研究工具插件，提供需求检查、任务管理、候选结构核验、代表结构推荐和证据报告。接入 MatterGen，保留 DiffCSP++ 模板适配器；第二模型尚未通过真实计算验收。

MatPilot is a capability-aware materials workflow plugin for DeepSeek Harness. It connects research requirements, model execution and traceable candidate evidence without training a new LLM or changing MatterGen's neural network.

| 组件 | 当前开发版 | 下载与说明 |
|---|---|---|
| Python 核心 | `0.2.0.dev14` | [wheel 与 SHA256](releases/0.2.0.dev14/) |
| Harness 插件与环境部署包 | `0.2.0-dev.12` | [安装文件](releases/harness/0.2.0-dev.12/) · [部署指南](docs/deployment.md) |

两个版本号属于不同组件；当前安装配方与包内 wheel 均固定为 core dev14。开发版尚未发布到 npm 或 PyPI，安装包验证不等于已在每台用户机器完成部署。

## 能做什么

- 保留原文需求及对应关系，检查模型能力、条件组合、单位和采样预算。
- 固定已审阅方案，持久化执行任务，记录失败尝试并保留有效的部分结果。
- 核验 CIF、组成、结构身份和等价重复，给出候选推荐理由与排除原因。
- 绑定结构版本、指标来源和方法；缺少证据时返回未知，方法不可比时不混排。
- 输出可追溯报告，准备后续性质预测计划；计划接口本身不执行预测模型。

当前默认 `auto` 对支持的离子材料采用 `ionic_mixed_valence_v1`，不支持的体系明确回退。跨材料 `triage_v2`、显式性质证据和预测准备接口保留；`ionic_ranked_v2`、`ionic_complexity_v3` 是可选策略，未替换默认策略。详见[候选推荐](docs/candidate_recommendation.md)、[跨材料使用指南](docs/recommendation_v2.md)和[性质预测证据契约](docs/property_predictor_contract.md)。

Python 核心提供 12 个 MCP 工具；Harness 环境部署工具另行提供。

| 工具 | 作用 |
|---|---|
| `get_capabilities` | 查询模型、检查点、条件和单位 |
| `prepare_plan` | 检查并固定任务方案 |
| `submit_job` | 提交已授权方案，拦截重复提交 |
| `get_job` / `control_job` | 查询、停止及恢复任务 |
| `get_results` | 返回结构文件与校验值 |
| `screen_candidates` | 核验结构与所选指标 |
| `recommend_candidates` | 推荐已有候选并提供审计记录 |
| `get_candidate_evidence` | 查询候选证据与可比性 |
| `prepare_property_prediction` | 准备预测计划及证据契约 |
| `compare_runs` | 比较可比任务的完成数量与耗时 |
| `build_report` | 保存任务报告与证据 |

## 源码安装与固定样本演示

需要 Python 3.10 或以上。在仓库根目录建立独立环境：

```text
python -m venv .venv
```

Windows：

```text
.venv\Scripts\python -m pip install .
.venv\Scripts\python -m matpilot --config examples/config.demo.json demo
```

Linux：

```sh
.venv/bin/python -m pip install .
.venv/bin/python -m matpilot --config examples/config.demo.json demo
```

演示使用固定 NaCl 样本，无需 GPU 或 AI。wheel 不包含示例配置，单独安装 wheel 时需从同版本仓库取得 `examples/`。真实 MatterGen 默认禁用；已有模型环境通过配置中的命令、工作目录和 WSL 参数连接。第二模型配置见[多模型部署说明](docs/multimodel_setup.md)。

## 验证与边界

最新[验证摘要](docs/validation_summary_20261101.md)区分软件回归和科学证据。固定 100 结构研究的主方法命中真实前 50 名中的 **11/20**，随机期望为 **10/20**；MACE 归档标量对照为 **20/20**，但收敛状态未知，未注册为可用 Service 指标，不能替代主方法结果。

[公开复现数据与命令](benchmarks/ranking100/)可离线核对六种方法的排名指标。本轮没有新增模型推断、几何弛豫或 DFT。既有开发对照尚未证明整体耗时或 API 费用下降，详见[作用与证据](docs/contribution_and_evidence.md)及[历史对照记录](docs/history.md)。

结构可解析、组成匹配、有限价态规则可行或进入推荐清单，都不证明稳定性、可合成性、催化或耐腐蚀性能。原文映射仍需审阅；工作进程意外崩溃后的自动接管尚未实现，心跳迟到不会触发自动重跑。

开发检查与 CI 使用固定样本和故障注入：

```sh
python -m pip install . -r benchmarks/study_drivers/requirements.txt
python -m unittest discover -s tests -v
node --test benchmarks/harness_study.test.mjs benchmarks/study_drivers/harness_bridge.test.mjs
node --test benchmarks/deployment/*.test.mjs
```

## 仓库导航

| 目录 | 内容 |
|---|---|
| `src/` | Python 核心与模型适配器 |
| `packages/` | Harness 插件与环境部署实现 |
| `examples/` | 示例请求、配置和模板 |
| `docs/` | 使用说明、接口契约与验证边界 |
| `tests/` / `benchmarks/` | 回归测试、固定夹具、研究工具与复现数据 |
| `releases/` | 当前开发版安装文件及校验清单 |

旧版安装包、过程验收记录、调研草稿和生成报告通过[历史资料入口](docs/history.md)访问。新生成的报告与日志由 `.gitignore` 排除，避免再次混入源码目录。

代码采用 MIT 许可证，第三方组件和权重遵守各自授权，见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。MatPilot 是独立项目，与其他同名研究系统无隶属关系；[AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills) 是同类工作与部分桥接设计的复用来源。

</details>
