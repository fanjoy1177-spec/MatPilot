# Windows 本机演示启动包

首次使用请从[项目首页](../../README.md)复制整段提示词。此目录供检查安装行为和重建启动包使用。

## 安装范围

面向 Windows 10 / 11 x64，电脑需具备系统自带的 curl.exe、tar.exe 和 Windows PowerShell。推荐预留 2 GiB 可用空间。脚本在当前用户的 `%LOCALAPPDATA%\MatPilot\demo-14-12-v1` 下安装独立 Python 和固定依赖。也可以为 `setup.cmd` 提供一个短的、本机空目录作为第一个参数。路径会写入生成的本机插件包，请勿移动环境或把本机副本转发给其他人。

| 文件 | 用途 |
|---|---|
| `setup.cmd` | 从 NuGet 下载 Python 3.12.10 x64，核对 SHA256，解压到独立目录 |
| `requirements.txt` | 固定 67 个 Python 依赖的版本和 Windows 兼容 wheel 哈希 |
| `prepare.py` | 验证原包及核心，安装依赖，检查 MCP 与演示后端，生成带本机连接路径的 TGZ |
| `original.tgz` | 启动 ZIP 中的原版 Harness dev12 插件，取自[仓库发行目录](../../releases/harness/0.2.0-dev.12/) |

Python 依赖先从 PyPI 获取，失败后使用阿里云 PyPI 镜像。两者使用同一份哈希清单。安装器不修改系统 PATH、PowerShell 执行策略或 Harness 的用户配置，不读取模型账户。插件安装与启用交给 Harness 的插件管理工具，相关权限由用户在客户端确认。

本机 TGZ 中仅调整 `package/cordis.patch.yml` 的默认配置，填入本机 Python 路径、演示配置路径及 `useManagedEnvironment=false`。原包的执行代码和所有依赖保持原样。若此前安装过材策，先核实现有连接，避免覆盖或重复注册。切换到其他环境可使用[桌面接入指南](../../docs/desktop_setup.md)。

## 复核和重建

在仓库根目录运行 `python scripts/windows-demo/build.py`，仅需 Python 标准库。输出为 `releases/harness/MatPilot-Windows-demo.zip`，SHA256 应为 `52e403cd53a3f0acbfac222b66fc917d4b3222c99ee7589bc8affd0b8448f470`。更新任一输入后应同步更新下载地址、校验清单和首页提示词。

只有本次运行退出码为 0 且输出 `demo_ready_for_harness_install` 时，才用本次返回的 `bundle_path` 安装。成功后仍需在 Harness 内实际调用 `get_capabilities`。本机 `ready.json` 记录脚本最后一次成功的准备结果，无法证明当前桌面对话已连接。

## 恢复与移除

若网络中断，恢复网络后在原目录重跑，已安装的依赖和缓存可复用。不要同时启动多个安装任务。如果此目录存在其他文件、演示配置已改动或本机 TGZ 不一致，先保留原目录，另选空目录。卸载时先在 Harness 中停用并移除本机插件，备份 `demo-data` 中需要的任务和报告，再移除该演示专用目录。
