# AIVane plugin for Codex and Claude Code

Record & Replay on Windows, provided by AIVane: do a browser or Windows app task once, and your agent replays it through AIVane Desktop, faster and without spending tokens on each step. The plugin also runs reusable AIVane browser automations: scrape websites, extract data to CSV, Excel or Google Sheets, fill forms, sign in to portals and download files.

The plugin adds two skills:

- `record-replay`: installs and connects AIVane Desktop on Windows, then records, saves, replays, runs a recording for every row of a spreadsheet, schedules it, creates webhooks and repairs runs;
- `computer-automation`: lists, runs, follows and stops AIVane automations, on this computer or in AIVane's cloud browser.

## Codex

```bash
codex plugin marketplace add aivanelabs/ai-rpa
```

Then open `/plugins` and install **Record & Replay (AIVane)**. The Codex plugin bundles no MCP server: the local server's path depends on the installation, so the `record-replay` skill installs AIVane Desktop and writes the connection itself. Ask Codex: "Set up Record & Replay for me."

## Claude Code

```bash
claude plugin marketplace add aivanelabs/ai-rpa
claude plugin install aivane@aivane
```

The Claude Code plugin also connects the AIVane cloud MCP server `https://app.aivane.net/mcp` (run `/mcp`, select `aivane` and authenticate). For Record & Replay on Windows, ask Claude Code to set it up; the skill connects the local AIVane Desktop server.

## Generated files

`skills/*/` in this plugin are generated copies of the repository's `skills/record-replay/` and `skills/computer-automation/`. Edit the sources, then run `python scripts/sync_plugin_skills.py`.

Manifests: `plugin.json` (Codex, portable format), `.claude-plugin/plugin.json` and `.mcp.json` (Claude Code).

Privacy: https://aivane.net/privacy/ · Terms: https://aivane.net/terms/ · Support: support@aivane.net

License: MIT
