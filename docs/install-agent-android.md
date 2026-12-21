# Installing the AIVane Android app for agent-android

This guide covers the prerequisites for controlling an Android phone over LAN with the `agent-android` CLI and skill (beta). It needs no AIVane Desktop and no AIVane account.

## 1. Install the app

1. Download the AIVane Android app from [aivane.net/download](https://aivane.net/download) (the APK is also attached to [GitHub Releases](https://github.com/aivanelabs/ai-rpa/releases)).
2. Enable `Install unknown apps` for your browser or file manager.
3. Install the APK on your Android device; it will appear as **AIVane** in the launcher.

## 2. Connect to the same LAN

Use a trusted network. The local service starts with the app. Without an access code, reachable clients can send legacy commands without pairing. Set a code in Settings › LAN control › Port and access code before enabling phone permissions, or stop the service in LAN control.

- Make sure the desktop/laptop and phone are on the same Wi-Fi network (no VPN/proxy).
- Find the phone's address in the AIVane app: Settings › LAN control. It shows the address (for example `http://192.168.3.207:8080`) while the service runs; tap **Copy address**, or **Start service** first if it is stopped.
- If you set an access code in LAN control › Port and access code, configure `AIVANE_API_TOKEN` privately in the CLI environment. Keep the access code out of chat, command lines and logs.
- Confirm connectivity with `adb connect <ip>:5555` (optional) and `curl http://<ip>:8080/health`.

## Why this beta uses the phone as the server

- The phone hosts the public beta HTTP service locally, and the desktop connects directly to it.
- The CLI talks to the phone over LAN HTTP. Use a private trusted network. Actions may leave selectors in a local session log, and an AI agent may relay tool results to its provider.
- No cloud service is required for the first-run smoke flow.
- The tradeoff is that the current beta works only on the local network. A future optional server-side or relay path is being considered for wider remote access.

## 3. Start the REPL service

Optionally use `examples/start-app-repl.sh` to launch the service via ADB:

```bash
./examples/start-app-repl.sh 192.168.3.207
```

If you already have an APK file locally, you can pass it as the second argument:

```bash
./examples/start-app-repl.sh 192.168.3.207 ./aivane.apk
```

The helper enables accessibility, starts the app, and tries to bring up the API service before checking `/health`.

Important:

- On some Android builds, ADB cannot enable accessibility automatically because changing secure settings requires `android.permission.WRITE_SECURE_SETTINGS`.
- If the helper prints a permission denial or `/health` shows `"accessibilityEnabled": false`, open Android Settings and enable the AIVane accessibility service manually.
- Until accessibility is enabled, `/health` and `apps` may work, but `launch`, `list`, `tap`, `input`, and other UI-inspection commands can still fail.

On Windows PowerShell, you can use the matching helper:

```powershell
.\examples\start-app-repl.ps1 192.168.3.207
```

If you already have an APK file locally:

```powershell
.\examples\start-app-repl.ps1 192.168.3.207 .\aivane.apk
```

If you are not using ADB, do this manually on the phone before moving on:

1. Open the AIVane app.
2. Enable the AIVane accessibility service.
3. Keep the app open long enough for the local service to come up.
4. Open Settings › LAN control and tap **Copy address** (or **Start service** if it is stopped).
5. Confirm `curl http://<device-ip>:8080/health` returns JSON.

## 4. Run the first smoke

Install the desktop CLI first:

```bash
uv tool install aivane-agent-android
```

If `agent-android` is not found afterwards, run:

```bash
uv tool update-shell
```

Then reopen the terminal and retry.

1. Open the REPL client:  
   `agent-android --repl --url http://<device-ip>:8080`
2. Inside the REPL save the URL (`set url ...`) and run: `health`, `apps`, `la <package>`, `list`, `tap <refId>`, `input <refId>`, `back`, `press home`.
3. Inspect the result with `list`. Skip screenshots during setup. A screenshot writes a file and requires an explicit request and a new local path, even if Android screen sharing was already allowed.

This smoke ensures the base APIs and CLI actions function before automating larger flows.

### Optional account library upload

Only workflow export needs the local validator. If missing, install it with permission and make its command available on `PATH`.

```bash
uv tool install aivane-template-linter==0.1.4
```

Only upload at the user's request. First review the exported ZIP for private selectors and confirm its destination account, HTTPS server and workspace. Browser sign-in authorizes the CLI. The optional upload sends the workflow ZIP and revision metadata to that library.

```bash
agent-android sign-in --url https://account.example.com
agent-android save demo-app --upload --url http://<device-ip>:8080 --session demo
```

Use the phone URL and session from your recording on `save`. The upload prints a library automation ID and revision ID. Keep the directory and ZIP if the upload fails, and repeat the same command to resume. The CLI refreshes expired access tokens automatically. Sign in again to the same account if the session can no longer be refreshed. Run `agent-android sign-out` to revoke the current device session and clear its stored credentials.

## 5. Wrap the flow in a skill

This repository ships public skill references under [`skills/`](../skills/), especially [`skills/agent-android/SKILL.md`](../skills/agent-android/SKILL.md).

- Install the CLI first: `uv tool install aivane-agent-android`
- Install the skill with:

```bash
npx skills add aivanelabs/ai-rpa --skill agent-android
```

- Confirm the CLI smoke flow works before relying on the skill in a larger automation loop.

## If `agent-android` commands stop working

- Check whether the AIVane app has exited or the local API service on the phone is no longer running.
- Retry the health check first: `curl http://<device-ip>:8080/health`
- If health still fails, confirm the phone IP did not change and that both devices are still on the same LAN.


