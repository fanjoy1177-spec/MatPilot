# 材策 MatPilot

在 DeepSeek Harness 中用中文准备材料任务、检查候选晶体，并导出 CIF 结构文件和报告。第一次使用，建议先用固定的 NaCl 样本跑通流程，无需显卡。

**[① 下载材策插件（TGZ）](https://raw.githubusercontent.com/fanjoy1177-spec/MatPilot/b1724353a0c6522dd61574756d62dab5f00ce8aa/releases/harness/0.2.0-dev.12/dsh-matpilot-0.2.0-dev.12.tgz)　　[② 打开接入指南](docs/teacher.md)　　[下载打印版 PDF](https://github.com/fanjoy1177-spec/MatPilot/raw/refs/heads/main/docs/MatPilot-guide.pdf)**

还没有桌面端？先安装 [DeepSeek Harness](https://deepseek.com/download/) 并配置模型账户，确认普通对话可用。插件声明支持 `>=0.2.1-rc.2 <0.3.0`。仓库记录的桌面联调版本为 0.2.1-rc.2，官网下载的新版本仍需按下方步骤核验。对话费用取决于账户。

## 第一步　安装并启用

1. 下载上方插件，保留 `dsh-matpilot-0.2.0-dev.12.tgz` 原文件，**无需解压**。可在[备用下载目录](https://github.com/fanjoy1177-spec/MatPilot/tree/b1724353a0c6522dd61574756d62dab5f00ce8aa/releases/harness/0.2.0-dev.12/)获取同一文件并[核对校验值](https://github.com/fanjoy1177-spec/MatPilot/blob/b1724353a0c6522dd61574756d62dab5f00ce8aa/releases/harness/0.2.0-dev.12/SHA256SUMS.txt)。
2. 打开 Harness 的 **插件 → 添加插件**，粘贴文件的完整路径，去掉两端引号，安装并启用。
3. 在「已安装插件」找到下方卡片。看到卡片说明插件已安装，接下来还要连接计算环境。

![已安装插件中的材策卡片，右侧为启用开关](docs/images/native-plugin-card.png)

## 第二步　按电脑条件选择接入方式

| 你的情况 | 接下来怎么做 |
|---|---|
| Windows 已有 WSL2，或使用 Linux x86_64 | 继续下方演示，联网并预留至少 2 GiB，无需预装 Python |
| Windows 没有 WSL2 | 按[手动接入指南](docs/teacher.md#manual)使用原生 Python，然后从下方「检查连接」继续 |
| 已有材策环境 | [填写已有环境的两个路径](docs/desktop_setup.md#已有环境手动连接) |
| 要用 GPU 生成新结构 | [配置 MatterGen 并验证一个候选](docs/teacher.md#mattergen)，需 NVIDIA GPU，新环境至少预留 12 GiB |

当前自动安装支持 Linux x86_64 和 Windows WSL2。macOS 暂无托管安装路径。

### 自动接入演示环境

保持插件设置中的托管环境优先选项开启。将下面的文字逐条复制到 Harness 对话中。先检查电脑条件。

```text
请调用材策的环境检查和安装规划工具，两次都明确指定 mode=demo。列出阻塞项、安装位置和下载内容。只做计划，不安装，不生成材料。
```

确认计划为 `demo`、目录合适且没有阻塞项，再发送下一条。若安装中断，可询问「查看上次安装进度和失败原因，恢复原任务」。

```text
我确认这个 demo 计划，请安装并返回任务编号。查询进度，等安装完成且 MCP 验证通过后，激活这个环境，保持真实计算关闭。
```

## 第三步　检查连接

新建对话，发送下面的指令。

```text
实际调用 get_capabilities，显示核心版本、后端和真实计算开关。若调用失败，请原样说明，先不要提交任务。
```

演示接入成功时，应看到核心版本 **0.2.0.dev14**、后端 **demo**、真实计算开关 **false**。插件 dev12 与核心 dev14 是配套版本。若结果不符，先看[手动连接与排错](docs/teacher.md#manual)。

## 第四步　拿到第一份报告

```text
只用 demo。以 Na-Cl 为元素体系，准备 2 个固定样本，每批 1 个。请展示方案编号、后端和数量，等我确认。
```

核对方案编号、后端和数量，再确认执行。

```text
确认执行刚才的 demo 方案。请返回任务编号，查询至结束，检查组成和重复结构，生成报告并列出 CIF、报告和证据文件的实际路径。
```

打开返回的报告，核对任务编号、样本来源和去重结果。本版命令行固定样本实测得到 **2 个 CIF，去重后 1 个独立结构**。演示使用固定样本，真实材料性质仍需独立验证。

---

[部署与恢复](docs/deployment.md) · [候选推荐](docs/candidate_recommendation.md) · [验证结果](docs/validation_summary_20261101.md) · [公开复现](benchmarks/ranking100/) · [历史版本](docs/history.md)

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

