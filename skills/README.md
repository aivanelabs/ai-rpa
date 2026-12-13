# Skills

Installable agent skills from `aivanelabs/ai-rpa`. Each skill lives in its own directory with a `SKILL.md` and can be installed on its own with the [skills.sh CLI](https://skills.sh) (`npx skills add`; add `-g -a <agent>` to install globally for one agent, for example `-g -a codex`).

### Desktop & browser

| Skill | What it does | Platform | Install |
| --- | --- | --- | --- |
| [`record-replay`](record-replay/SKILL.md) | Record a browser or desktop app task once, then let Codex, Claude Code or Cursor replay it through AIVane Desktop (no tokens per replay), run it for every spreadsheet row, schedule it and repair it | Windows 10/11, macOS 12+; Chrome or Edge with the AIVane extension for websites | `npx skills add aivanelabs/ai-rpa --skill record-replay` |

The agent installs and connects AIVane Desktop itself: ask it "Install Record & Replay from github.com/aivanelabs/ai-rpa and set it up for me" ([INSTALL-FOR-AGENTS.md](../INSTALL-FOR-AGENTS.md)).

### Cloud MCP

| Skill | What it does | Platform | Install |
| --- | --- | --- | --- |
| [`computer-automation`](computer-automation/SKILL.md) | Run, follow and create saved AIVane automations from any MCP client (Claude, ChatGPT, Codex, Cursor, Hermes, OpenClaw): scraping to CSV, Excel or Google Sheets, form filling, portal sign-in and downloads | Any OS with the AIVane cloud MCP server (`https://app.aivane.net/mcp`, free account), or the local server of AIVane Desktop | `npx skills add aivanelabs/ai-rpa --skill computer-automation` |

### Android

| Skill | What it does | Platform | Install |
| --- | --- | --- | --- |
| [`agent-android`](agent-android/SKILL.md) | Control an Android phone over LAN from an agent or a terminal (beta): find and launch apps, inspect the screen, tap, type, swipe and save the steps as an Application | The AIVane Android app ([aivane.net/download](https://aivane.net/download)) on a phone in the same Wi-Fi, plus the `agent-android` CLI (`uv tool install aivane-agent-android`); [guide](../docs/android/README.md) | `npx skills add aivanelabs/ai-rpa --skill agent-android` |

`record-replay` and `computer-automation` are also published as one plugin, `plugins/aivane/`: for Codex (marketplace `.agents/plugins/marketplace.json`, no bundled MCP server) and for Claude Code (marketplace `.claude-plugin/marketplace.json`, with the cloud MCP server).

## Maintenance rule

Add every new scenario skill (a skill for one kind of task or site) under `skills/<name>/` so it can be installed on its own with `npx skills add aivanelabs/ai-rpa --skill <name>`. Do not add it to the default plugin `plugins/aivane/`: the plugin keeps only the core entry skills, `record-replay` and `computer-automation`, so installing it stays small and predictable.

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


