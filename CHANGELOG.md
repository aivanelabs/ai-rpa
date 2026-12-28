# Changelog

All notable changes to this repository are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and repository releases use [Semantic Versioning](https://semver.org/). The `agent-android` CLI and the template linter keep their own package versions on PyPI.

## [Unreleased]

## [0.2.7] - 2026-12-27

Android 1.0.43 improves automation creation and replay. Template linter 0.1.6 adds checks for browser workflows and resumable stages.

## [0.2.6] - 2026-12-22

AIVane 1.0.42 for Android improves replay when a welcome screen appears only on first launch and helps automation creation identify search fields. Template linter 0.1.5 updates the Windows window resizing and screenshot definitions.

## [0.2.5] - 2026-12-20

AIVane 1.0.41 for Android adds AI web automation in the built-in browser. Read a list, check a price or fill a form without Accessibility or screen sharing. Save the task on your phone and tap Run to repeat it.

## [0.2.4] - 2026-12-16

AIVane 1.0.40 for Android turns a supported web list into a reusable form-filling workflow. Review the first row, then run the rest and skip completed records on this phone. Includes CSV and Google Sheets support.

## [0.2.3] - 2026-12-14

AIVane 1.0.36 for Android lets you build automations manually, play step pictures in full screen and choose whether to save screenshots before a run. It also fixes missing Google Calculator results.

## [0.2.2] - 2026-12-14

AIVane 1.0.35 for Android lets you review saved step pictures, edit steps manually or with AI, and restore earlier versions of a phone automation.

## [0.2.1] - 2026-12-13

AIVane 1.0.34 for Android adds guided tutorials, run inputs, completion notifications, recent runs and AI credit usage.

### Fixed

- The template linter (`aivane-template-linter` 0.1.4) now accepts `loadedTableColumn` for Android table reads.
- The template linter (`aivane-template-linter` 0.1.3) checks Applications against the current OperationType and guard condition schemas; 0.1.2 still carried the June schemas.
- The `aivane` plugin is version 1.2.0, so plugin users receive the updated Record & Replay skill.

## [0.2.0] - 2026-12-13

The repository now leads with Record & Replay for AI agents: record a browser or desktop task once and let Claude Code, Codex or Cursor replay it.

### Added

- **Record & Replay skill** (`skills/record-replay`) for Codex, Claude Code and Cursor on Windows and macOS. Record a task in Chrome, Edge or a desktop app once, then ask your agent to replay it, run it for every row of a spreadsheet, show a screenshot of a run, schedule it or give it a webhook. When a site changes, the agent repairs the run with you. You can also describe a task in words or let the agent do it once with AIVane's tools and keep it.
- **One-sentence install for agents** ([INSTALL-FOR-AGENTS.md](INSTALL-FOR-AGENTS.md)): the agent installs the free AIVane Desktop for Windows or macOS, connects itself and opens the AIVane browser extension's store page in your own browser.
- **Plugins**: a Codex plugin ("Record & Replay (AIVane)") and a Claude Code plugin with the cloud MCP server, both from this repository's marketplaces.
- **Computer automation skill** (`skills/computer-automation`, previously named `aivane`): run, follow and create saved AIVane automations from any MCP client, including the cloud server `https://app.aivane.net/mcp`, with run receipts and self-healing.
- **Phone tasks in Record & Replay**: with a phone paired to AIVane Desktop, your agent can record a task on the phone and replay it later.
- **Save Android recordings as Applications** (`agent-android` 0.1.9, template linter 0.1.2): successful taps and typing over LAN are recorded on your computer; `agent-android save` exports and checks them, `session clear` discards them, and `save --upload` with `sign-in` stores them in your AIVane account library.
- A short Record & Replay demo video at the top of the README.

### Changed

- The README, descriptions and skills list now put Record & Replay first, computer automation second and Android phone control third. Every `npx skills add` command installs one named skill.
- The Android app is downloaded from [aivane.net/download](https://aivane.net/download); GitHub Releases attach the same APK. The repository no longer contains `aivane.apk`.
- The Android guides match the current AIVane app: the phone's address is in Settings › LAN control › Copy address, and an optional access code is passed with `--token`.
- Recorded Android input targets the element by its locator, and steps that only have screen coordinates are labelled as such.

### Fixed

- Installing from the Codex desktop app on Windows no longer puts AIVane into Codex's private folder, where Windows and the browser extension could not find it. Setup also works after the AIVane folder was deleted by hand, and the agent asks for full access once instead of failing inside a command sandbox.
- The installer download resumes and retries after a stalled connection.
- Website recordings started by an agent begin by themselves after the countdown instead of waiting for you to press Record.
- `agent-android --list` and other tree output no longer fail on Windows when the output is piped to an agent or a file.
- The app launch chooser can be selected explicitly when Android asks which app should open.
- The `computer-automation` skill's description parses as valid YAML.

## [0.1.8] - 2026-06-09

Earlier releases and their APKs: [GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases).

[Unreleased]: https://github.com/aivanelabs/ai-rpa/compare/v0.2.7...HEAD
[0.2.7]: https://github.com/aivanelabs/ai-rpa/compare/v0.2.6...v0.2.7
[0.2.6]: https://github.com/aivanelabs/ai-rpa/compare/v0.2.5...v0.2.6
[0.2.5]: https://github.com/aivanelabs/ai-rpa/compare/v0.2.4...v0.2.5
[0.2.4]: https://github.com/aivanelabs/ai-rpa/compare/v0.2.3...v0.2.4
[0.2.3]: https://github.com/aivanelabs/ai-rpa/compare/v0.2.2...v0.2.3
[0.2.2]: https://github.com/aivanelabs/ai-rpa/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/aivanelabs/ai-rpa/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/aivanelabs/ai-rpa/compare/v0.1.8...v0.2.0
[0.1.8]: https://github.com/aivanelabs/ai-rpa/releases/tag/v0.1.8
