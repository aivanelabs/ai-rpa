# 让你的 AI agent 学会 Record & Replay

在浏览器或桌面应用里给 Codex、Claude Code 或 Cursor 演示一次任务，之后随时让它替你回放；这项能力由 AIVane 插件提供。

把这句话粘贴给你的 agent：

```text
Install Record & Replay from github.com/aivanelabs/ai-rpa and set it up for me.
```

- **更快。** AIVane 直接回放保存的步骤，不用 agent 再把每一步点一遍。
- **回放不耗 Token。** agent 只负责启动运行和读取结果，步骤本身不用 AI。
- **安装由 agent 完成。** 它会安装 Windows 或 macOS 版 AIVane Desktop（免费，无需账号）、完成连接，并告诉你何时重启。

English: [README.md](README.md)

## Record & Replay

重启 agent 之后，直接对它说：

- "Record me downloading this month's invoice from my supplier's portal."（录我从供应商门户下载本月发票。）完成一次操作后按 **Finish and hand to <agent>**。
- "Run the invoice download."（运行发票下载。）"Show me a screenshot of the result."（给我看结果截图。）
- "Do this for every row of orders.xlsx."（按 orders.xlsx 的每一行各做一遍。）
- "Run it every day at 9:00."（每天 9:00 运行。）"Give me a webhook for it."（给它一个 webhook。）定时和 webhook 取决于你的 AIVane 套餐，套餐不包含时 agent 会告诉你。
- 网站改版时，agent 会和你一起修复这次运行，不用从头再录。

可以录制 Chrome 或 Edge 中的网页（需要 AIVane 扩展，agent 会给你链接；暂不支持 Safari），以及 Windows 和 macOS 上的桌面应用。录制和回放都在你的电脑上运行；你也可以在 AIVane 窗口中查看它们。

agent 的安装步骤：[INSTALL-FOR-AGENTS.md](INSTALL-FOR-AGENTS.md)。skill：[`skills/record-replay`](skills/record-replay/SKILL.md)。如果想自己只装 skill 或插件：

```bash
# skills.sh CLI；把 codex 换成 claude-code 或 cursor
npx skills add aivanelabs/ai-rpa -g -a codex -s record-replay computer-automation

# Codex 插件；然后打开 /plugins，安装 "Record & Replay (AIVane)"
codex plugin marketplace add aivanelabs/ai-rpa
```

## 演示视频

### Android：添加日程

https://github.com/user-attachments/assets/f4e48dd4-386c-4df5-936e-37c3fa650fd4

### Android：小红书搜索

https://github.com/user-attachments/assets/7024b34b-73cd-4cc5-857e-90a84c341110

## 选择你的路径

| 我想要… | 使用 | 详情 |
| --- | --- | --- |
| **① 录制一次任务，让 agent 回放**（Windows 或 macOS；Codex、Claude Code、Cursor） | [`skills/record-replay`](skills/record-replay/SKILL.md) + 由 agent 安装的 AIVane Desktop | [Record & Replay](#record--replay) |
| **② 从其他客户端运行已保存的自动化**（Claude、ChatGPT、Hermes、OpenClaw、Linux） | [`skills/computer-automation`](skills/computer-automation/SKILL.md) + AIVane 云端 MCP 服务器 | [其他连接方式](#其他连接方式) |
| **③ 通过局域网控制 Android 手机**（beta） | [`skills/agent-android`](skills/agent-android/SKILL.md) + `agent-android` CLI | [通过局域网控制 Android 手机](#通过局域网控制-android-手机beta) |

## 其他连接方式

**AIVane Cloud**（`https://app.aivane.net/mcp`，Streamable HTTP，OAuth 登录，免费 AIVane 账号）在 AIVane 云端浏览器中运行已保存的自动化，适用于任意系统：抓取网站并把数据提取到 CSV、Excel 或 Google Sheets，填写表单，登录门户并下载文件。它不能录制；一个客户端只连接一个 AIVane 服务器。

```bash
# 适用于任意 agent 的 skill
npx skills add aivanelabs/ai-rpa --skill computer-automation

# Claude Code 插件（skill 加云端 MCP 服务器）；之后运行 /mcp，选择 aivane 并完成认证
claude plugin marketplace add aivanelabs/ai-rpa
claude plugin install aivane@aivane

# Hermes Agent
hermes skills install aivanelabs/ai-rpa/skills/computer-automation
```

Claude（claude.ai、Claude Desktop）、ChatGPT 和 VS Code 在各自的连接器或 MCP 设置中使用同一地址连接。各客户端的配置方法见 [`skills/computer-automation/references/setup.md`](skills/computer-automation/references/setup.md) 和 [aivane.net/docs/ai-tools](https://aivane.net/docs/ai-tools/)，更多安装方式见 [skills/README.md](skills/README.md)。

## 通过局域网控制 Android 手机（beta）

**AIVane Android REPL Beta** 让桌面端或 AI agent 控制 Android 手机：查看 UI、点击、输入、启动应用、截图，全部通过局域网本地完成。

先从 [GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases) 下载 APK 安装到手机，并开启 AIVane 无障碍服务。然后：

```bash
uv tool install aivane-agent-android
npx skills add aivanelabs/ai-rpa --skill agent-android
agent-android --health --url http://<device-ip>:8080
```

包含演示视频、快速上手、REPL 命令、模板上传和校验的完整指南：[docs/android/README_CN.md](docs/android/README_CN.md)。

### 保存 Android Application

单次命令、REPL 和 `save` 使用相同的手机端点 URL 和 `--session` 名称。记录以端点 URL 标识设备。手机地址变更后会使用另一份记录，换成同一地址的另一部手机则会共用原记录。省略 `--session` 时使用 `default`，换一个名称即可单独记录新流程。

从当前代码库安装校验工具，以使用其中的 `android.press.enter`、`android.touch.drag` 和 `android.touch.longPress` 操作定义。PyPI 的 0.1.1 版本缺少这些定义。请在当前 Python 环境中安装，并确保该环境的脚本目录在 `PATH` 中。

```bash
python -m pip install -e clients/template-linter
agent-android --launch com.example.app --url http://<device-ip>:8080 --session demo
agent-android --repl --url http://<device-ip>:8080 --session demo
# In the REPL, use l to find a field, i <refId> <text> to type, and q to exit.
agent-android save demo-app --url http://<device-ip>:8080 --session demo
```

操控端只记录手机确认成功的交互操作，查看界面和失败的操作不会写入。`save` 运行本地校验，成功后保留 `demo-app/` 和 `demo-app.zip`。键入的文本会变成 `input_1` 等必填回放参数。点击定位器可能包含元素的可见文本或无障碍描述，这些内容会写入记录和导出产物。记录和导出只需 CLI、手机 API 和本地校验工具，无需 AIVane 服务器、桌面应用或 Business 账号。

如要清空指定端点和会话的动作记录，请运行 `agent-android session clear --url http://<device-ip>:8080 --session demo`。

在包含 `/executeApplication` 执行绑定修复的 Android APK 上，可以传入新的参数值来回放 ZIP。

```bash
agent-android --application-bundle demo-app.zip --url http://<device-ip>:8080 --variables '{"input_1":"new text"}'
```

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [`INSTALL-FOR-AGENTS.md`](INSTALL-FOR-AGENTS.md) | agent 安装 AIVane Desktop（Windows 或 macOS）并完成连接的步骤 |
| [`skills/`](skills/README.md) | 可安装的 agent skill：`record-replay/`（基于 AIVane Desktop 的 Record & Replay）、`computer-automation/`（通过 MCP 运行浏览器和桌面自动化）和 `agent-android/`（Android 局域网 beta） |
| [`plugins/`](plugins/aivane/README.md) | `plugins/aivane/` 为 Codex（插件市场文件 [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json)）和 Claude Code（插件市场文件 [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json)，另含云端 MCP 服务器）打包 `record-replay` 和 `computer-automation` |
| [`examples/`](examples/README.md) | AIVane 示例自动化（Application），以及 Android smoke flow 和 ADB 启动辅助脚本 |
| `clients/` | 可发布的 Python 包：[`clients/python/`](clients/python/README.md)（`aivane-agent-android`，命令 `agent-android`）和 [`clients/template-linter/`](clients/template-linter/README.md)（`aivane-template-linter`，命令 `aivane-template-lint`） |
| `docs/` | [`docs/android/`](docs/android/README_CN.md) Android beta 指南（链接 `docs/` 下的 quickstart、安装、协议、权限、发布文档）；[`docs/templates/`](docs/templates/README.md) 模板编写和校验；[`docs/operation-types/`](docs/operation-types/README.md) OperationType 参考；`docs/assets/` 媒体资源 |
| `scripts/` | 仓库工具，例如把 `skills/record-replay/` 和 `skills/computer-automation/` 复制进插件的 `sync_plugin_skills.py` |
| `aivane.apk` | Android REPL beta 的 APK 构建（正式版本见 [GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases)） |

## 贡献、安全、许可证

在已激活的 Python 3.11+ 虚拟环境中，从仓库根目录运行两套 Python 单元测试。

```bash
python -m pip install pytest -e clients/python -e clients/template-linter
pytest -m "not device"
```

- [CONTRIBUTING.md](CONTRIBUTING.md)
- [SECURITY.md](SECURITY.md)
- [LICENSE](LICENSE)（MIT）
- 官网：[aivane.net](https://aivane.net/) · 支持：`support@aivane.net` · 隐私：[aivane.net/privacy](https://aivane.net/privacy/) · 条款：[aivane.net/terms](https://aivane.net/terms/)
