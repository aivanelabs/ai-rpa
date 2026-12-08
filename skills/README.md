# Skills

Installable agent skills from `aivanelabs/ai-rpa`. Each skill lives in its own directory with a `SKILL.md`.

| Skill | Who it is for | What it needs |
| --- | --- | --- |
| [`record-replay/`](record-replay/SKILL.md) | Codex, Claude Code and Cursor users on Windows or macOS who want Record & Replay: do a browser or desktop app task once, then the agent replays it through AIVane Desktop (faster, no tokens per step), runs it for every spreadsheet row, schedules it, creates webhooks and repairs runs | Windows 10/11 or macOS 12+. The agent installs and connects AIVane Desktop itself ([INSTALL-FOR-AGENTS.md](../INSTALL-FOR-AGENTS.md)); browser recordings need the AIVane extension for Chrome or Edge |
| [`computer-automation/`](computer-automation/SKILL.md) | Anyone who wants an AI agent (Claude, ChatGPT, Codex, Cursor, Hermes, OpenClaw and other MCP clients) to run, follow and create AIVane browser and desktop automations: scraping and data extraction to CSV, Excel or Google Sheets, form filling, portal sign-in and downloads | The AIVane MCP server: cloud `https://app.aivane.net/mcp` (OAuth, free account) or the local server of AIVane Desktop for Windows or macOS |
| [`agent-android/`](agent-android/SKILL.md) | Developers who want an agent or a terminal to control an Android phone over LAN (beta): launcher app discovery, launch, inspect, and stepwise interaction | The installed `agent-android` CLI and the AIVane Android REPL APK on a phone in the same network ([guide](../docs/android/README.md)) |

`record-replay` and `computer-automation` are also published as one plugin, `plugins/aivane/`: for Codex (marketplace `.agents/plugins/marketplace.json`, no bundled MCP server) and for Claude Code (marketplace `.claude-plugin/marketplace.json`, with the cloud MCP server).

## Install the `record-replay` skill

The simplest way: ask your agent "Install Record & Replay from github.com/aivanelabs/ai-rpa and set it up for me." It follows [INSTALL-FOR-AGENTS.md](../INSTALL-FOR-AGENTS.md).

skills.sh CLI (replace `codex` with `claude-code` or `cursor`):

```bash
npx skills add aivanelabs/ai-rpa -g -a codex -s record-replay computer-automation
```

Codex plugin:

```bash
codex plugin marketplace add aivanelabs/ai-rpa
```

Then open `/plugins` and install **Record & Replay (AIVane)**.

## Install the `computer-automation` skill

skills.sh CLI (Codex, Claude Code, Cursor and other agents):

```bash
npx skills add aivanelabs/ai-rpa --skill computer-automation
```

Hermes Agent:

```bash
hermes skills install aivanelabs/ai-rpa/skills/computer-automation
```

Claude Code plugin (skill plus the cloud MCP server):

```bash
claude plugin marketplace add aivanelabs/ai-rpa
claude plugin install aivane@aivane
```

Then run `/mcp` in Claude Code, select `aivane` and authenticate.

OpenClaw: `openclaw skills install computer-automation` (published on ClawHub).

The skill only explains how to use AIVane; the agent still needs the AIVane MCP server connected. Setup for each client is in [`computer-automation/references/setup.md`](computer-automation/references/setup.md) and at https://aivane.net/docs/ai-tools/.

`plugins/aivane/skills/record-replay/` and `plugins/aivane/skills/computer-automation/` are generated copies (plugins cannot reference files outside their directory). Edit `skills/<name>/` and run `python scripts/sync_plugin_skills.py`; CI runs it with `--check`.

## Scope

`agent-android` is a thin wrapper around the AIVane public protocol and the installed `agent-android` CLI. `record-replay` and `computer-automation` are thin guides to the AIVane MCP tools; connection setup for clouds and other clients lives only in `computer-automation/references/setup.md`, and the AIVane Desktop install steps only in `INSTALL-FOR-AGENTS.md`.
Keep them aligned with the checked-in protocol, CLI, and docs in this repository and with https://aivane.net/docs/ai-tools/.

## How To Use `agent-android` Today

- Install the CLI first: `uv tool install aivane-agent-android`
- If the command is not found afterwards, run: `uv tool update-shell`
- Install the skill from GitHub:

```bash
npx skills add aivanelabs/ai-rpa --skill agent-android
```

- Start by validating the phone connection with the CLI.
- After the smoke flow works, use the checked-in skill as-is or adapt it for your environment.

### Codex Example

For Codex, the simplest starting point is to use the installed skill or copy the core loop from `agent-android/SKILL.md`:

```text
Use the `agent-android` CLI.
Verify /health first, then inspect -> act -> inspect.
Prefer `apps`, `launch`, `list`, `tap`, `input`, `swipe`, `back`, and `screenshot`.
Re-run `list` after every UI action because refIds may change.
```


