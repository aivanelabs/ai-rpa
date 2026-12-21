# 通过局域网控制 Android 手机（Beta）

英文版见 [README.md](README.md)。

**直接在手机上使用。** 在「新建自动化」里选择「网页」，描述任务并附上网址。例如「读取 https://aivane.net/practice/customers/ 表格里的客户名称」。检查结果，点「保存自动化」，下次在网页任务列表中点「运行」。这些任务保存在本机，使用内置浏览器，无需开启无障碍服务或屏幕共享。AI 创建需要登录并消耗积分。官网 APK 还提供「手机应用」选项。

请使用可信网络。局域网服务随应用启动。访问码为空时，能连接到旧版接口的客户端可以不经配对发送指令。建议在授予手机权限前，先在「设置」的局域网控制页设置访问码，或在该页停止服务。

**AIVane** Android 应用让桌面端或 AI agent 控制 Android 手机：查看 UI、点击、输入、启动应用、截图，全部通过局域网本地完成。本指南介绍命令行用法，不需要 AIVane Desktop，也不需要账号。如果想用 AIVane Desktop 录制手机任务、让 agent 回放，请看主 README 的 [Android 手机自动化](../../README_CN.md#android-手机自动化beta)。

它包括一个可直接安装的 `agent-android` CLI，加上一个可从 GitHub 安装的 [`agent-android` skill](../../skills/agent-android/SKILL.md)，面向 Codex、Claude Code、OpenClaw 等工具。

如果要在 AI agent 中运行浏览器和桌面自动化，请改用 [`computer-automation` skill](../../skills/computer-automation/SKILL.md)。

## 演示视频

### 添加日程

https://github.com/user-attachments/assets/f4e48dd4-386c-4df5-936e-37c3fa650fd4

### 小红书搜索

https://github.com/user-attachments/assets/7024b34b-73cd-4cc5-857e-90a84c341110

## 从这里开始

- 现在已经有现成可安装的 CLI 和 skill 入口，优先使用下面这些命令，不再把仓库内相对路径脚本当作主入口。
- 下载应用：[aivane.net/download](https://aivane.net/download)（[GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases) 也附有 APK）
- 安装 CLI：`uv tool install aivane-agent-android`
- 安装 skill：`npx skills add aivanelabs/ai-rpa --skill agent-android`

## 3 步跑通

1. 在手机上安装应用，并开启 AIVane 无障碍服务。让手机和电脑连在同一个 Wi-Fi 上，在 AIVane › Settings › LAN control 里点 **Copy address** 复制手机地址（服务停止时先点 Start service）。如果在那里设置了访问码，请在本地为 CLI 安全配置 `AIVANE_API_TOKEN`。
2. 安装 CLI：

```bash
uv tool install aivane-agent-android
```

如果之后找不到 `agent-android`，先运行：

```bash
uv tool update-shell
```

然后重新打开终端。如果你想让当前 Linux shell 立刻生效，可以执行：

```bash
export PATH="$HOME/.local/bin:$PATH"
```

3. 验证手机可达：

```bash
agent-android --health --url http://<device-ip>:8080
```

如果成功，再启动 REPL：

```bash
agent-android --repl --url http://<device-ip>:8080
```

## 选一条路径

### 给人手动使用

如果你想在桌面端手动控制手机，直接用 CLI：

1. 从 [aivane.net/download](https://aivane.net/download) 下载应用
2. 用 `uv tool install aivane-agent-android` 安装 CLI
3. 运行 `agent-android --repl --url http://<device-ip>:8080`
4. 在 REPL 中按这个短循环操作：`health` -> `apps` -> `la <package>` -> `list` -> 一个动作 -> `list`

### 给 AI Agent 使用

如果你想让 Codex、Claude Code 或其他 agent 驱动手机：

1. 用 `uv tool install aivane-agent-android` 安装 CLI
2. 安装 skill：

```bash
npx skills add aivanelabs/ai-rpa --skill agent-android
```

3. 给 agent 一个明确任务，例如：

```text
Use the installed agent-android skill to:
1. check phone health
2. list launcher apps
3. launch Settings
4. inspect visible UI nodes
5. tap the Wi-Fi entry
```

## 第一条成功路径

手机可达后，最短可行的 smoke flow 是：

1. `agent-android --repl --url http://<device-ip>:8080`
2. `set url http://<device-ip>:8080`
3. `health`
4. `apps`
5. `la <package>`
6. `list`
7. `tap <refId>`
8. `list`

如果你想看完整安装路径，请看 [install-agent-android.md](../install-agent-android.md) 和 [quickstart.md](../quickstart.md)。

## 模板和文件同步

如果一个工作流包含一个主模板和多个子模板，优先把目录打成 zip 后作为应用包执行。手机会在这个 zip 的作用域内解析子模板，避免和手机本地同名模板冲突：

```bash
agent-android --application-bundle app.zip --main-template-file __main__.json --url http://<device-ip>:8080
```

如果你想把单独的图片、普通二进制文件或一次性本地文件推送到手机端 REPL 可访问的本地路径，可以用 CLI 上传：

```bash
agent-android --upload foo.json --remote-path Templates/foo.json --url http://<device-ip>:8080
```

默认会覆盖目标文件。需要拒绝覆盖时加 `--no-overwrite`。如果文件在某个 URL 上，需要让手机端模板自己下载并保存，请用 `http.download`；它适合图片、JSON 模板、zip、文本文件和其他二进制文件。`http.get` 仍然适合把文本或 JSON 响应读入变量。

## 模板校验

如果你想在真机执行前检查单个模板或 application bundle，可以安装模板 linter：

```bash
uv tool install aivane-template-linter
aivane-template-lint my-app -r
```

它会检查 JSON 格式、OperationType 参数、变量引用，以及 `app.json` 主模板解析、`template.execute` 子模板调用和跨模板参数关系。

模板开发说明见 [docs/templates/](../templates/README.md)，OperationType 参考见 [docs/operation-types/](../operation-types/README.md)。

## 这个 Beta 是什么

- 基于局域网的本地优先 Android 自动化
- 既支持人工使用的 REPL，也支持 agent 使用的 skill
- 对外命令是 `agent-android`
- 适合 inspect -> act -> inspect 的工作流

## 这个 Beta 不是什么

- 不是云端手机农场
- 不是默认可跨公网远程控制
- 不是 iOS 工具
- 不是可视化录制器工作流

## 为什么让手机本身充当 Web Server

- 手机本地运行轻量 HTTP 服务，电脑直接连接 `http://<device-ip>:8080`
- UI 读取、点击、输入、截图都留在手机和控制端之间
- 第一条 smoke flow 不依赖云端中转
- 当前代价是只支持局域网

## 安装来源

- PyPI 包名：`aivane-agent-android`
- 对外命令：`agent-android`
- 模板 linter 包名：`aivane-template-linter`
- 模板 linter 命令：`aivane-template-lint`
- Skill：[`skills/agent-android/`](../../skills/agent-android/SKILL.md)
- 应用下载：[aivane.net/download](https://aivane.net/download)（[GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases) 也附有 APK）

## Android 文档

- [Quickstart](../quickstart.md)
- [安装指南](../install-agent-android.md)
- [Agent 示例](../agent-examples.md)
- [公开协议 v1](../protocol-v1.md)
- [权限说明](../permissions.md)
- [已知限制](../known-limitations.md)
- [发布检查清单](../release-checklist.md)
- [Smoke flow](../../examples/smoke-flow.md) 以及 ADB 启动辅助脚本 [`start-app-repl.sh`](../../examples/start-app-repl.sh) / [`start-app-repl.ps1`](../../examples/start-app-repl.ps1)

这些文件保留在 `docs/` 下原来的位置，因为已发布的 `agent-android` skill 链接到了它们。
