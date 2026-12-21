# Record & Replay：给 AI agent 的浏览器和桌面自动化（Claude Code、Codex、Cursor）

Record & Replay 让 AI agent 具备浏览器和桌面自动化能力：在 Chrome、Edge 或 Windows、macOS 桌面应用里录一次任务，之后 Claude Code、Codex 或 Cursor 随时替你回放，更快，而且回放不消耗 Token。它由开源的 AIVane 插件和免费的 AIVane Desktop 提供。

把这句话粘贴给你的 agent：

```text
Install Record & Replay from github.com/aivanelabs/ai-rpa and set it up for me.
```

https://github.com/user-attachments/assets/343148b6-4c07-40e7-abe9-c7e652723d06

- **更快。** AIVane 直接回放保存的步骤，不用 agent 再把每一步点一遍。
- **回放不耗 Token。** agent 只负责启动运行和读取结果，步骤本身不用 AI。
- **安装由 agent 完成。** 它会安装 Windows 或 macOS 版 AIVane Desktop（免费，无需账号）、完成连接，并告诉你何时重启。

English: [README.md](README.md)

## Record & Replay

重启 agent 之后，直接对它说：

- "Record me downloading this month's invoice from my supplier's portal."（录我从供应商门户下载本月发票。）AIVane 会打开网站，倒数 3 秒后开始录制。照常做一遍，然后按 AIVane 工具条上的 **Finish and hand to Codex**（按钮上显示的是你的 agent 名称）。
- "Run the invoice download."（运行发票下载。）"Show me a screenshot of the result."（给我看结果截图。）
- "Do this for every row of orders.xlsx."（按 orders.xlsx 的每一行各做一遍。）
- "Run it every day at 9:00."（每天 9:00 运行。）"Give me a webhook for it."（给它一个 webhook。）定时和 webhook 取决于你的 AIVane 套餐，套餐不包含时 agent 会告诉你。
- 网站改版时，agent 会和你一起修复这次运行，不用从头再录。

可以录制 Chrome 或 Edge 中的网页（需要 AIVane 扩展，agent 会在你自己的浏览器里打开扩展的商店页；暂不支持 Safari），以及 Windows 和 macOS 上的桌面应用。录制和回放都在你的电脑上运行；你也可以在 AIVane 窗口中查看它们。

agent 的安装步骤：[INSTALL-FOR-AGENTS.md](INSTALL-FOR-AGENTS.md)。skill：[`skills/record-replay`](skills/record-replay/SKILL.md)。如果想自己只装 skill 或插件：

```bash
# skills.sh CLI；把 codex 换成 claude-code 或 cursor
npx skills add aivanelabs/ai-rpa -g -a codex -s record-replay computer-automation

# Codex 插件；然后打开 /plugins，安装 "Record & Replay (AIVane)"
codex plugin marketplace add aivanelabs/ai-rpa
```

## 选择你的路径

| 我想要…… | 使用 | 详情 |
| --- | --- | --- |
| **① 录一次任务，让 agent 以后回放**（Windows 或 macOS；Codex、Claude Code、Cursor） | [`skills/record-replay`](skills/record-replay/SKILL.md) + AIVane Desktop，由 agent 安装 | [Record & Replay](#record--replay) |
| **② 在任何客户端运行已保存的自动化**（Claude、ChatGPT、Hermes、OpenClaw、Linux；不装桌面应用） | [`skills/computer-automation`](skills/computer-automation/SKILL.md) + AIVane 云端 MCP 服务器 | [在任何客户端运行自动化](#在任何客户端运行自动化) |
| **③ 自动化 Android 手机**（beta） | 单独使用 AIVane Android 应用，配合 AIVane Desktop，或通过局域网使用 [`skills/agent-android`](skills/agent-android/SKILL.md) 命令行 | [Android 手机自动化](#android-手机自动化beta) |

如果它帮你省了时间，在 GitHub 上点个 star，能让更多人找到它。

## 在任何客户端运行自动化

**AIVane Cloud**（`https://app.aivane.net/mcp`，Streamable HTTP，OAuth 登录，免费 AIVane 账号）在 AIVane 的云端浏览器中运行已保存的自动化，任何操作系统都能用：抓取和提取数据到 CSV、Excel 或 Google Sheets、填写表单、登录门户并下载文件。云端不能录制；每个客户端只连接一个 AIVane 服务器。

```bash
# 适用于任何 agent 的 skill
npx skills add aivanelabs/ai-rpa --skill computer-automation

# Claude Code 插件（skill 加云端 MCP 服务器）；然后运行 /mcp，选择 aivane 并完成登录
claude plugin marketplace add aivanelabs/ai-rpa
claude plugin install aivane@aivane

# Hermes Agent
hermes skills install aivanelabs/ai-rpa/skills/computer-automation
```

Claude（claude.ai、Claude Desktop）、ChatGPT 和 VS Code 在各自的连接器或 MCP 设置中填同一个地址即可。各客户端的设置方法：[`skills/computer-automation/references/setup.md`](skills/computer-automation/references/setup.md) 和 [aivane.net/docs/ai-tools](https://aivane.net/docs/ai-tools/)。更多安装方式：[skills/README.md](skills/README.md)。

## Android 手机自动化（beta）

从 [aivane.net/download](https://aivane.net/download) 安装 **AIVane** Android 应用（[GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases) 也附有 APK）。

**自动化网页任务。** 在「新建自动化」里选择「网页」，描述任务并附上网址。例如「读取 https://aivane.net/practice/customers/ 表格里的客户名称」。检查结果，点「保存自动化」，下次在网页任务列表中点「运行」。这些任务保存在本机，使用内置浏览器，无需开启无障碍服务或屏幕共享。AI 创建需要登录并消耗积分。官网 APK 还提供「手机应用」选项。

请使用可信网络。局域网服务随应用启动。访问码为空时，能连接到旧版接口的客户端可以不经配对发送指令。建议在授予手机权限前，先在「设置」的局域网控制页设置访问码，或在该页停止服务。

**手动编排手机操作。** 登录后选择「新建自动化」和「手动添加步骤」，输入名称，添加步骤后选择「保存自动化」。运行手机操作时，按提示开启无障碍服务。

**配合 AIVane Desktop。** 在电脑上打开 AIVane › Devices › Connect phone，选择这部手机，输入手机上 Settings › LAN control 页面显示的配对码。之后你的 agent 就能录制手机上的任务（"Record me adding a calendar event on my phone"），以后像其他录制一样回放。手机登录 AIVane 账号后，还能在手机上查看和运行你的自动化，也能用文字描述生成新的自动化（New automation；描述功能需要包含它的 AIVane 套餐）。

**通过局域网用命令行（开发者）。** 不需要 AIVane Desktop，也不需要账号。让手机和电脑连在同一个 Wi-Fi 上，然后在 AIVane › Settings › LAN control 里点 **Copy address** 复制手机地址（服务停止时先点 Start service）：

```bash
uv tool install aivane-agent-android
npx skills add aivanelabs/ai-rpa --skill agent-android
agent-android --health --url http://<device-ip>:8080
```

如果在 LAN control › Port and access code 里设置了访问码，请在本地为 CLI 安全配置 `AIVANE_API_TOKEN`。完整指南（快速开始、REPL 命令、模板上传和校验）：[docs/android/README_CN.md](docs/android/README_CN.md)。

### 演示视频

添加日程：

https://github.com/user-attachments/assets/f4e48dd4-386c-4df5-936e-37c3fa650fd4

小红书搜索：

https://github.com/user-attachments/assets/7024b34b-73cd-4cc5-857e-90a84c341110

### 保存 Android Application

`save`、`session clear`、`sign-in` 和 `sign-out` 需要 `agent-android` 0.1.9 或更高版本。

单次命令、REPL 和 `save` 使用相同的手机端点 URL 和 `--session` 名称。记录以端点 URL 标识设备。手机地址变更后会使用另一份记录，换成同一地址的另一部手机则会共用原记录。省略 `--session` 时使用 `default`，换一个名称即可单独记录新流程。

`save` 还需要 0.1.2 或更高版本的模板校验工具，其中包含 `android.press.enter`、`android.touch.drag` 和 `android.touch.longPress` 的操作定义。请在当前 Python 环境中安装，并确保该环境的脚本目录在 `PATH` 中。

```bash
python -m pip install "aivane-template-linter>=0.1.2"
agent-android --launch com.example.app --url http://<device-ip>:8080 --session demo
agent-android --repl --url http://<device-ip>:8080 --session demo
# In the REPL, use l to find a field, i <refId> <text> to type, and q to exit.
agent-android save demo-app --url http://<device-ip>:8080 --session demo
```

操控端只记录手机确认成功的交互操作，查看界面和失败的操作不会写入。`save` 运行本地校验，成功后保留 `demo-app/` 和 `demo-app.zip`。键入的文本会变成 `input_1` 等必填回放参数。点击定位器可能包含元素的可见文本或无障碍描述，这些内容会写入记录和导出产物。记录和导出只需 CLI、手机 API 和本地校验工具，无需 AIVane 服务器、桌面应用或 Business 账号。

如要清空指定端点和会话的动作记录，请运行 `agent-android session clear --url http://<device-ip>:8080 --session demo`。

传入新的参数值即可在手机上回放 ZIP（已在 AIVane 应用 1.0.33 上验证）：

```bash
agent-android --application-bundle demo-app.zip --url http://<device-ip>:8080 --variables '{"input_1":"new text"}'
```

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [`INSTALL-FOR-AGENTS.md`](INSTALL-FOR-AGENTS.md) | agent 安装 AIVane Desktop（Windows 或 macOS）并完成连接的步骤 |
| [`skills/`](skills/README.md) | 可安装的 agent skill：`record-replay/`（基于 AIVane Desktop 的 Record & Replay）、`computer-automation/`（通过 MCP 在任何客户端运行和创建自动化）和 `agent-android/`（通过局域网控制 Android 手机，beta） |
| [`plugins/`](plugins/aivane/README.md) | `plugins/aivane/` 为 Codex（插件市场文件 [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json)）和 Claude Code（插件市场文件 [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json)，另含云端 MCP 服务器）打包 `record-replay` 和 `computer-automation` |
| [`examples/`](examples/README.md) | AIVane 示例自动化（Application），以及 Android smoke flow 和 ADB 启动辅助脚本 |
| `clients/` | 可发布的 Python 包：[`clients/python/`](clients/python/README.md)（`aivane-agent-android`，命令 `agent-android`）和 [`clients/template-linter/`](clients/template-linter/README.md)（`aivane-template-linter`，命令 `aivane-template-lint`） |
| `docs/` | [`docs/android/`](docs/android/README_CN.md) Android 指南（链接 `docs/` 下的 quickstart、安装、协议、权限、发布文档）；[`docs/templates/`](docs/templates/README.md) 模板编写和校验；[`docs/operation-types/`](docs/operation-types/README.md) OperationType 参考；`docs/assets/` 媒体资源 |
| `scripts/` | 仓库工具，例如把 `skills/record-replay/` 和 `skills/computer-automation/` 复制进插件的 `sync_plugin_skills.py` |
| [`CHANGELOG.md`](CHANGELOG.md) | 每个版本的变化 |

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
