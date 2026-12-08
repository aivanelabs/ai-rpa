# Record & Replay for your AI agent

Show Codex, Claude Code or Cursor a browser or desktop app task once, and it replays the task for you whenever you ask, provided by the AIVane plugin.

Paste this into your agent:

```text
Install Record & Replay from github.com/aivanelabs/ai-rpa and set it up for me.
```

- **Faster.** AIVane replays the saved steps directly instead of your agent working through every click again.
- **No tokens per replay.** Your agent starts the run and reads the result; the steps themselves use no AI.
- **Your agent does the setup.** It installs AIVane Desktop for Windows or macOS (free, no account), connects it and tells you when to restart.

中文说明：[README_CN.md](README_CN.md)

## Record & Replay

After the restart, just talk to your agent:

- "Record me downloading this month's invoice from my supplier's portal." Do the task once; press **Finish and hand to <agent>**.
- "Run the invoice download." "Show me a screenshot of the result."
- "Do this for every row of orders.xlsx."
- "Run it every day at 9:00." "Give me a webhook for it." (Schedules and webhooks depend on your AIVane plan; the agent tells you if yours does not include them.)
- When a site changes, the agent repairs the run with you instead of starting over.

Recordings work in Chrome or Edge (with the AIVane extension, which the agent links for you; Safari is not supported yet) and in desktop apps on Windows and macOS. Recordings and replays run on your computer; you can also see them in the AIVane window.

How the agent installs it: [INSTALL-FOR-AGENTS.md](INSTALL-FOR-AGENTS.md). The skill: [`skills/record-replay`](skills/record-replay/SKILL.md). To install only the skills or the plugin yourself:

```bash
# skills.sh CLI; replace codex with claude-code or cursor
npx skills add aivanelabs/ai-rpa -g -a codex -s record-replay computer-automation

# Codex plugin; then open /plugins and install "Record & Replay (AIVane)"
codex plugin marketplace add aivanelabs/ai-rpa
```

## See it in action

### Android: add a calendar event

https://github.com/user-attachments/assets/f4e48dd4-386c-4df5-936e-37c3fa650fd4

### Android: search on Xiaohongshu

https://github.com/user-attachments/assets/7024b34b-73cd-4cc5-857e-90a84c341110

## Choose your path

| I want to... | Use | Details |
| --- | --- | --- |
| **① Record a task once and let my agent replay it** (Windows or macOS; Codex, Claude Code, Cursor) | [`skills/record-replay`](skills/record-replay/SKILL.md) + AIVane Desktop, installed by the agent | [Record & Replay](#record--replay) |
| **② Run saved automations from other clients** (Claude, ChatGPT, Hermes, OpenClaw, Linux) | [`skills/computer-automation`](skills/computer-automation/SKILL.md) + the AIVane cloud MCP server | [Other ways to connect](#other-ways-to-connect) |
| **③ Control an Android phone over LAN** (beta) | [`skills/agent-android`](skills/agent-android/SKILL.md) + the `agent-android` CLI | [Android phone control over LAN](#android-phone-control-over-lan-beta) |

## Other ways to connect

**AIVane Cloud** (`https://app.aivane.net/mcp`, Streamable HTTP, OAuth sign-in, free AIVane account) runs saved automations in AIVane's cloud browser from any OS: scraping and data extraction to CSV, Excel or Google Sheets, form filling, portal sign-in and downloads. It cannot record; connect only one AIVane server per client.

```bash
# skill for any agent
npx skills add aivanelabs/ai-rpa --skill computer-automation

# Claude Code plugin (skills plus the cloud MCP server); then run /mcp, select aivane and authenticate
claude plugin marketplace add aivanelabs/ai-rpa
claude plugin install aivane@aivane

# Hermes Agent
hermes skills install aivanelabs/ai-rpa/skills/computer-automation
```

Claude (claude.ai, Claude Desktop), ChatGPT and VS Code connect from their own connector or MCP settings with the same address. Setup for each client: [`skills/computer-automation/references/setup.md`](skills/computer-automation/references/setup.md) and [aivane.net/docs/ai-tools](https://aivane.net/docs/ai-tools/). More install options: [skills/README.md](skills/README.md).

## Android phone control over LAN (beta)

**AIVane Android REPL Beta** controls an Android phone from your desktop or AI agent: inspect UI, tap, type, launch apps, and capture screenshots locally over LAN.

First install the APK from [GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases) on the phone and enable the AIVane accessibility service. Then:

```bash
uv tool install aivane-agent-android
npx skills add aivanelabs/ai-rpa --skill agent-android
agent-android --health --url http://<device-ip>:8080
```

Full guide with demos, quickstart, REPL commands, template upload and validation: [docs/android/README.md](docs/android/README.md).

### Save an Android Application

Use the same phone endpoint URL and `--session` name for one-off commands, the REPL, and `save`. The endpoint URL identifies the device for recording. If a phone's address changes, it has a separate recording. A different phone at the same URL shares that recording. Omit `--session` to use `default`, or choose a new name to start a separate recording.

Install the linter from this checkout so `save` has the bundled schemas for `android.press.enter`, `android.touch.drag`, and `android.touch.longPress`. These schemas are missing from PyPI release 0.1.1. Run the install in your active Python environment with its scripts directory on `PATH`.

```bash
python -m pip install -e clients/template-linter
agent-android --launch com.example.app --url http://<device-ip>:8080 --session demo
agent-android --repl --url http://<device-ip>:8080 --session demo
# In the REPL, use l to find a field, i <refId> <text> to type, and q to exit.
agent-android save demo-app --url http://<device-ip>:8080 --session demo
```

Successful interactive UI actions are recorded on the controlling machine. Inspections and failed actions are omitted. `save` runs the local linter and writes `demo-app/` and `demo-app.zip` after a successful export. Entered text becomes required replay inputs such as `input_1`. Tap locators can contain the tapped element's visible text or accessibility description, which is stored in the recording and export. Recording and export require only the CLI, phone API, and local linter. No AIVane server, desktop app, or Business account is required.

To discard the recorded actions for this endpoint and session, run `agent-android session clear --url http://<device-ip>:8080 --session demo`. Use an explicit session name to select the recording you want to clear.

On an Android APK with the `/executeApplication` binding fix, replay the ZIP with replacement input values:

```bash
agent-android --application-bundle demo-app.zip --url http://<device-ip>:8080 --variables '{"input_1":"new text"}'
```

## Repository layout

| Path | Contents |
| --- | --- |
| [`INSTALL-FOR-AGENTS.md`](INSTALL-FOR-AGENTS.md) | Steps an agent follows to install AIVane Desktop (Windows or macOS) and connect itself |
| [`skills/`](skills/README.md) | Installable agent skills: `record-replay/` (Record & Replay with AIVane Desktop), `computer-automation/` (browser and desktop automations via MCP) and `agent-android/` (Android LAN beta) |
| [`plugins/`](plugins/aivane/README.md) | `plugins/aivane/` bundles `record-replay` and `computer-automation` for Codex (marketplace [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json)) and Claude Code (marketplace [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json), plus the cloud MCP server) |
| [`examples/`](examples/README.md) | Example AIVane automations (Applications), plus the Android smoke flow and ADB launch helpers |
| `clients/` | Publishable Python packages: [`clients/python/`](clients/python/README.md) (`aivane-agent-android`, command `agent-android`) and [`clients/template-linter/`](clients/template-linter/README.md) (`aivane-template-linter`, command `aivane-template-lint`) |
| `docs/` | [`docs/android/`](docs/android/README.md) Android beta guide (it links the quickstart, install, protocol, permissions and release docs in `docs/`); [`docs/templates/`](docs/templates/README.md) template authoring and linting; [`docs/operation-types/`](docs/operation-types/README.md) OperationType reference; `docs/assets/` media |
| `scripts/` | Repository tooling, for example `sync_plugin_skills.py`, which copies `skills/record-replay/` and `skills/computer-automation/` into the plugin |
| `aivane.apk` | Android REPL beta APK build (releases are on [GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases)) |

## Contributing, security, license

Run both Python unit suites from the repository root in an active Python 3.11+ virtual environment.

```bash
python -m pip install pytest -e clients/python -e clients/template-linter
pytest -m "not device"
```

- [CONTRIBUTING.md](CONTRIBUTING.md)
- [SECURITY.md](SECURITY.md)
- [LICENSE](LICENSE) (MIT)
- Website: [aivane.net](https://aivane.net/) · Support: `support@aivane.net` · Privacy: [aivane.net/privacy](https://aivane.net/privacy/) · Terms: [aivane.net/terms](https://aivane.net/terms/)
