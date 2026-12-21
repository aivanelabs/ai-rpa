# Record & Replay for AI agents: browser and desktop automation for Claude Code, Codex and Cursor

Record & Replay gives AI agents browser and desktop automation: record a task once in Chrome, Edge or a Windows or macOS desktop app, and Claude Code, Codex or Cursor replays it whenever you ask, faster and with no tokens per replay. It is provided by the open-source AIVane plugin and the free AIVane Desktop app.

Paste this into your agent:

```text
Install Record & Replay from github.com/aivanelabs/ai-rpa and set it up for me.
```

https://github.com/user-attachments/assets/343148b6-4c07-40e7-abe9-c7e652723d06

- **Faster.** AIVane replays the saved steps directly instead of your agent working through every click again.
- **No tokens per replay.** Your agent starts the run and reads the result; the steps themselves use no AI.
- **Your agent does the setup.** It installs AIVane Desktop for Windows or macOS (free, no account), connects it and tells you when to restart.

中文说明：[README_CN.md](README_CN.md)

## Record & Replay

After the restart, just talk to your agent:

- "Record me downloading this month's invoice from my supplier's portal." AIVane opens the site and starts recording after a 3-second countdown. Do the task once, then press **Finish and hand to Codex** on the AIVane toolbar (the button names your agent).
- "Run the invoice download." "Show me a screenshot of the result."
- "Do this for every row of orders.xlsx."
- "Run it every day at 9:00." "Give me a webhook for it." (Schedules and webhooks depend on your AIVane plan; the agent tells you if yours does not include them.)
- When a site changes, the agent repairs the run with you instead of starting over.

Recordings work in Chrome or Edge with the AIVane extension (the agent opens its store page in your own browser; Safari is not supported yet) and in desktop apps on Windows and macOS. Recordings and replays run on your computer; you can also see them in the AIVane window.

How the agent installs it: [INSTALL-FOR-AGENTS.md](INSTALL-FOR-AGENTS.md). The skill: [`skills/record-replay`](skills/record-replay/SKILL.md). To install only the skills or the plugin yourself:

```bash
# skills.sh CLI; replace codex with claude-code or cursor
npx skills add aivanelabs/ai-rpa -g -a codex -s record-replay computer-automation

# Codex plugin; then open /plugins and install "Record & Replay (AIVane)"
codex plugin marketplace add aivanelabs/ai-rpa
```

## Choose your path

| I want to... | Use | Details |
| --- | --- | --- |
| **① Record a task once and let my agent replay it** (Windows or macOS; Codex, Claude Code, Cursor) | [`skills/record-replay`](skills/record-replay/SKILL.md) + AIVane Desktop, installed by the agent | [Record & Replay](#record--replay) |
| **② Run saved automations from any client** (Claude, ChatGPT, Hermes, OpenClaw, Linux; no desktop app) | [`skills/computer-automation`](skills/computer-automation/SKILL.md) + the AIVane cloud MCP server | [Computer automation from any client](#computer-automation-from-any-client) |
| **③ Automate an Android phone** (beta) | The AIVane Android app on its own, with AIVane Desktop or with the [`skills/agent-android`](skills/agent-android/SKILL.md) CLI over LAN | [Android phone automation](#android-phone-automation-beta) |

If this saves you time, a star on GitHub helps other people find it.

## Computer automation from any client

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

## Android phone automation (beta)

Install the **AIVane** Android app from [aivane.net/download](https://aivane.net/download) (the APK is also attached to [GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases)).

**Automate web pages.** In New automation, choose Web and describe a task with a website address. For example, “Read the customer names from https://aivane.net/practice/customers/”. Review the result, tap Save automation, then tap Run in the Web section. These tasks stay on this phone and use the built-in browser without Accessibility or screen sharing. AI creation requires sign-in and credits. The direct APK also offers Phone apps for native tasks.

Use a trusted network. The local service starts with the app. Without an access code, reachable clients can send legacy commands without pairing. Set a code in Settings › LAN control › Port and access code before enabling phone permissions, or stop the service in LAN control.

**Build phone steps manually.** Sign in, choose **New automation** and **Build steps manually**, enter a name, add steps and choose **Save automation**. Enable Accessibility when prompted to run phone actions.

Choose **Save step pictures** and **All steps** to capture each step. Protected screens are skipped. If screen sharing is off, you can start sharing or run once without pictures. In **Recent runs**, tap a picture for full-screen playback, pause or move between steps.

To change a saved phone automation, open it from **Automations**. Tap a step to edit it, then choose **Save new version**. Or choose **AI edit** and ask, for example, “Set the timeout for step 2 to 12 seconds.” Sending a request shares your message and editable steps with Hosted AI and uses credits. You can ask for another change before choosing **Apply and save**.

To restore an earlier version, tap the version below the automation name, select an earlier entry and choose **Restore**. This saves a new version and keeps the current one in history.

**With AIVane Desktop.** On the computer, open AIVane › Devices › Connect phone, pick the phone and type the pairing code it shows in Settings › LAN control. Your agent can then record a phone task ("Record me adding a calendar event on my phone") and replay it later, like any other recording.

**From the command line over LAN (developers).** No AIVane Desktop and no account are needed. Keep the phone and the computer on the same Wi-Fi, then copy the phone's address in AIVane › Settings › LAN control › **Copy address** (tap Start service first if it is stopped):

```bash
uv tool install aivane-agent-android
npx skills add aivanelabs/ai-rpa --skill agent-android
agent-android --health --url http://<device-ip>:8080
```

If you set an access code in LAN control › Port and access code, set `AIVANE_API_TOKEN` privately for the CLI. Full guide with quickstart, REPL commands, template upload and validation: [docs/android/README.md](docs/android/README.md).

### See it in action

Add a calendar event:

https://github.com/user-attachments/assets/f4e48dd4-386c-4df5-936e-37c3fa650fd4

Search on Xiaohongshu:

https://github.com/user-attachments/assets/7024b34b-73cd-4cc5-857e-90a84c341110

### Save an Android Application

`save`, `session clear`, `sign-in` and `sign-out` need `agent-android` 0.1.9 or later.

Use the same phone endpoint URL and `--session` name for one-off commands, the REPL, and `save`. The endpoint URL identifies the device for recording. If a phone's address changes, it has a separate recording. A different phone at the same URL shares that recording. Omit `--session` to use `default`, or choose a new name to start a separate recording.

`save` also needs the template linter 0.1.2 or later, which bundles the schemas for `android.press.enter`, `android.touch.drag`, and `android.touch.longPress`. Install it in your active Python environment with its scripts directory on `PATH`.

```bash
python -m pip install "aivane-template-linter>=0.1.2"
agent-android --launch com.example.app --url http://<device-ip>:8080 --session demo
agent-android --repl --url http://<device-ip>:8080 --session demo
# In the REPL, use l to find a field, i <refId> <text> to type, and q to exit.
agent-android save demo-app --url http://<device-ip>:8080 --session demo
```

Successful interactive UI actions are recorded on the controlling machine. Inspections and failed actions are omitted. `save` runs the local linter and writes `demo-app/` and `demo-app.zip` after a successful export. Entered text becomes required replay inputs such as `input_1`. Tap locators can contain the tapped element's visible text or accessibility description, which is stored in the recording and export. Recording and export require only the CLI, phone API, and local linter. No AIVane server, desktop app, or Business account is required.

To discard the recorded actions for this endpoint and session, run `agent-android session clear --url http://<device-ip>:8080 --session demo`. Use an explicit session name to select the recording you want to clear.

Replay the ZIP on the phone with replacement input values (verified with the AIVane app 1.0.33):

```bash
agent-android --application-bundle demo-app.zip --url http://<device-ip>:8080 --variables '{"input_1":"new text"}'
```

## Repository layout

| Path | Contents |
| --- | --- |
| [`INSTALL-FOR-AGENTS.md`](INSTALL-FOR-AGENTS.md) | Steps an agent follows to install AIVane Desktop (Windows or macOS) and connect itself |
| [`skills/`](skills/README.md) | Installable agent skills: `record-replay/` (Record & Replay with AIVane Desktop), `computer-automation/` (run and create automations via MCP from any client) and `agent-android/` (Android phone over LAN, beta) |
| [`plugins/`](plugins/aivane/README.md) | `plugins/aivane/` bundles `record-replay` and `computer-automation` for Codex (marketplace [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json)) and Claude Code (marketplace [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json), plus the cloud MCP server) |
| [`examples/`](examples/README.md) | Example AIVane automations (Applications), plus the Android smoke flow and ADB launch helpers |
| `clients/` | Publishable Python packages: [`clients/python/`](clients/python/README.md) (`aivane-agent-android`, command `agent-android`) and [`clients/template-linter/`](clients/template-linter/README.md) (`aivane-template-linter`, command `aivane-template-lint`) |
| `docs/` | [`docs/android/`](docs/android/README.md) Android guide (it links the quickstart, install, protocol, permissions and release docs in `docs/`); [`docs/templates/`](docs/templates/README.md) template authoring and linting; [`docs/operation-types/`](docs/operation-types/README.md) OperationType reference; `docs/assets/` media |
| `scripts/` | Repository tooling, for example `sync_plugin_skills.py`, which copies `skills/record-replay/` and `skills/computer-automation/` into the plugin |
| [`CHANGELOG.md`](CHANGELOG.md) | What changed in each release |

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
