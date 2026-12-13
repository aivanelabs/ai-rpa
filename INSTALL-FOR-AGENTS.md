# Install Record & Replay (instructions for AI agents)

You are an AI agent (Codex, Claude Code or Cursor) on the user's computer, and
the user asked you to install Record & Replay from this repository. Record &
Replay is provided by the AIVane plugin: AIVane Desktop records a task once
and replays it on this computer, so later runs are faster and use no tokens.
It is not a built-in feature of your agent; do not describe it as one.

Do every step yourself. The user only restarts the agent at the end. Do not
show the user commands, paths or setup notes unless a step fails.

Requirements: internet access and AIVane Desktop's system: Windows 10 or 11
(x64), or macOS 12 or later (Apple silicon or Intel). On Linux, stop and point
the user to "Other ways to connect" in the
[README](README.md#other-ways-to-connect) instead.

## 0. Check that you can install outside your sandbox

Installing a desktop app writes outside your workspace (the skills folder, the
AIVane application folder, the Windows registry, your own MCP config file) and
downloads from `aivane.net`. A command sandbox that blocks this cannot be
worked around step by step: on Windows, Codex's sandbox cannot add extra
writable folders even after the user approves them, and `curl` cannot open
HTTPS inside it.

So first run one harmless check outside the workspace:

- Windows: `New-Item -ItemType Directory -Force "$env:LOCALAPPDATA\AIVane-install-check" | Out-Null; Remove-Item "$env:LOCALAPPDATA\AIVane-install-check"`
- macOS: `mkdir -p "$HOME/.aivane-install-check" && rmdir "$HOME/.aivane-install-check"`

If it fails, or your commands are known to run sandboxed or offline (for
Codex: any permission mode other than Full access), do not try the steps
below and do not request folder permissions one by one. If you can ask to run
one command outside the sandbox, ask for that once for the whole setup.
Otherwise send exactly this kind of message (use your agent's name) and stop:

> Installing AIVane needs full access for one step. Switch this chat to
> **Full access** (Codex: the permission menu below the message box), then
> say "continue".

When the user continues, run the check again and go on. If the user does not
want to give full access, download the installer from
`https://aivane.net/download` for them only if you can; otherwise ask them to
install AIVane from there, then open AIVane > Settings > AI tools (MCP) and
follow the steps for your agent.

## 1. Install the skills

Pick your agent ID: `codex`, `claude-code` or `cursor`. Install both skills
globally (Node.js 18+ required):

```bash
npx -y skills add aivanelabs/ai-rpa -g -a codex -y -s record-replay computer-automation
```

Replace `codex` with your agent ID. If `npx` is not available, copy the two
folders `skills/record-replay` and `skills/computer-automation` of this
repository (download
`https://github.com/aivanelabs/ai-rpa/archive/refs/heads/main.zip` if you have
no checkout) into your agent's user skills folder (`~` is `%USERPROFILE%` on
Windows):

| Agent | User skills folder |
| --- | --- |
| Codex | `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/` |
| Cursor | `~/.cursor/skills/` |

Skip this step when the skills are already installed, for example through the
Codex or Claude Code plugin from this repository.

## 2-3. Install AIVane Desktop and connect it

Use the section for the user's system: [Windows](#windows) or
[macOS](#macos). Both scripts end with the line `AIVANE_INSTALL_OK`, or
`AIVANE_INSTALL_FAILED: <reason and next step>`.

### Windows

Save the script below as `%TEMP%\aivane-install.ps1` and run it with your
agent ID. Wait for it to finish (a first install takes a few minutes):

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:TEMP\aivane-install.ps1" -Client codex
```

What it does:

- Checks whether AIVane Desktop is installed. If it is, it upgrades only when
  the installed version is older than the newest release, and otherwise keeps
  it. It never stops AIVane or any other process itself; when an upgrade is
  needed, the AIVane installer asks the running app to close normally.
- Otherwise it downloads the newest installer from
  `https://aivane.net/downloads/windows/latest` into `%TEMP%`, checks it
  against the published SHA-256 file (or, if none is published, its Windows
  signature), and installs it silently with
  `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART` into
  `%LOCALAPPDATA%\Programs\AIVane`. No administrator rights are needed.
- Runs the installer through a one-time Windows scheduled task in the user's
  own session. Agent apps installed from the Microsoft Store (for example the
  Codex desktop app) have Windows redirect what their commands write into the
  app's private folder, where the browser extension and Windows cannot find
  AIVane; the task installs AIVane in its normal folder. A copy that an earlier
  setup left in such a private folder is removed first (after asking it to
  close). If the task cannot be created, it installs directly and checks that
  AIVane did not land in a private folder.
- Checks that `AIVane.exe` exists, then runs AIVane's own
  `--install-config <client>`, which adds or replaces only the `aivane` MCP
  server entry in your config file (Codex `%USERPROFILE%\.codex\config.toml`,
  Claude Code `%USERPROFILE%\.claude.json`, Cursor
  `%USERPROFILE%\.cursor\mcp.json`), keeps everything else and makes a
  one-time backup.
- Checks whether the AIVane browser extension is already in Chrome or Edge.
  If not, and the default browser is Chrome or Edge, it opens the extension's
  store page there, in the user's own browser (not your built-in browser,
  where the extension cannot work). It prints one line
  `AIVANE_EXTENSION: installed`, `AIVANE_EXTENSION: opened chrome|edge` or
  `AIVANE_EXTENSION: open-manually` for step 4.

```powershell
# aivane-install.ps1: install or upgrade AIVane Desktop and connect it to one AI agent.
param(
  [Parameter(Mandatory = $true)]
  [ValidateSet('codex', 'claude-code', 'cursor')]
  [string]$Client
)
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12

$LatestUrl = 'https://aivane.net/downloads/windows/latest'
$UninstallKey = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\{71872098-73D5-4FEA-8449-1B5A525710D8}_is1'
$DefaultAppDir = Join-Path $env:LOCALAPPDATA 'Programs\AIVane'
$Manual = 'download AIVane from https://aivane.net/download and install it, then run this script again'

function Stop-Install([string]$Message) {
  Write-Output "AIVANE_INSTALL_FAILED: $Message"
  exit 1
}

function ConvertTo-ReleaseVersion([string]$Text) {
  # '0.6.29' -> 0.6.29.2147483647 (a release sorts after its previews); '0.6.29-preview.1' -> 0.6.29.1
  if ($Text -notmatch '^\s*v?(\d+)\.(\d+)\.(\d+)(-[0-9A-Za-z.]+)?') { return $null }
  $major = [int]$Matches[1]; $minor = [int]$Matches[2]; $patch = [int]$Matches[3]; $suffix = $Matches[4]
  $preview = [int]::MaxValue
  if ($suffix) {
    $preview = 0
    if ($suffix -match '(\d+)$') { $preview = [int]$Matches[1] }
  }
  return New-Object System.Version -ArgumentList $major, $minor, $patch, $preview
}

# Agent apps from the Microsoft Store (MSIX, for example the Codex desktop app) can have Windows redirect what their
# commands write under %LOCALAPPDATA% into the app's private folder, even for commands without the app's identity.
# A copy installed there is invisible to Windows and the browser extension.
function Get-PrivateCopies {
  Get-ChildItem -LiteralPath (Join-Path $env:LOCALAPPDATA 'Packages') -Directory -ErrorAction SilentlyContinue |
    ForEach-Object { Join-Path $_.FullName 'LocalCache\Local\Programs\AIVane' } |
    Where-Object { Test-Path -LiteralPath (Join-Path $_ 'AIVane.exe') }
}

# Run setup through a one-time scheduled task in the user's own session, outside the agent's process tree.
# Returns the setup exit code, or $null when the task could not be used.
function Invoke-SetupInUserSession([string]$Installer, [string[]]$Arguments, [string]$AppDir) {
  $quoted = ($Arguments | ForEach-Object { "'" + $_.Replace("'", "''") + "'" }) -join ','
  # Create the target folder first: setup cannot create its backup folder when the folder was deleted by hand.
  $command = "New-Item -ItemType Directory -Force -Path '$($AppDir.Replace("'", "''"))' | Out-Null; " +
    "`$p = Start-Process -FilePath '$($Installer.Replace("'", "''"))' -ArgumentList $quoted -Wait -PassThru; exit `$p.ExitCode"
  $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($command))
  $task = 'AIVane setup ' + [Guid]::NewGuid().ToString('N').Substring(0, 8)
  try {
    $user = [Security.Principal.WindowsIdentity]::GetCurrent().Name
    $action = New-ScheduledTaskAction -Execute (Join-Path $PSHOME 'powershell.exe') -Argument "-NoProfile -NonInteractive -WindowStyle Hidden -EncodedCommand $encoded"
    $principal = New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited
    $settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 30)
    Register-ScheduledTask -TaskName $task -Action $action -Principal $principal -Settings $settings -Force -ErrorAction Stop | Out-Null
  } catch {
    Write-Output "Could not use a scheduled task for setup ($($_.Exception.Message)); installing directly."
    return $null
  }
  try {
    Start-ScheduledTask -TaskName $task -ErrorAction Stop
    $deadline = (Get-Date).AddMinutes(30)
    do {
      Start-Sleep -Seconds 3
      $info = Get-ScheduledTaskInfo -TaskName $task
      $state = (Get-ScheduledTask -TaskName $task).State
    } while (($state -eq 'Running' -or $info.LastTaskResult -eq 267011) -and (Get-Date) -lt $deadline)
    if ($state -eq 'Running') { Stop-Install 'Setup did not finish within 30 minutes. Restart the computer, then run this again.' }
    return [int]$info.LastTaskResult
  } finally {
    Unregister-ScheduledTask -TaskName $task -Confirm:$false -ErrorAction SilentlyContinue
  }
}

function Get-AppDir {
  $entry = Get-ItemProperty -Path $UninstallKey -ErrorAction SilentlyContinue
  if ($entry -and $entry.InstallLocation) { return $entry.InstallLocation.TrimEnd('\') }
  return $DefaultAppDir
}

if ([Environment]::OSVersion.Platform -ne 'Win32NT' -or -not [Environment]::Is64BitOperatingSystem) {
  Stop-Install 'AIVane Desktop needs 64-bit Windows 10 or 11.'
}

# Remove a copy that an earlier setup left in an agent app's private folder.
foreach ($privateDir in @(Get-PrivateCopies)) {
  Write-Output "Removing the AIVane copy that an earlier setup left in $privateDir."
  & (Join-Path $privateDir 'AIVane.exe') --request-exit | Out-Null
  Start-Sleep -Seconds 3
  # Only an AI agent's MCP connection to that copy is stopped (the agent reconnects after its restart).
  $mcpJava = Join-Path $DefaultAppDir 'resources\bundle\jre\bin\java.exe'
  $mcpJar = Join-Path $DefaultAppDir 'resources\bundle\helper\mcp-server.jar'
  Get-CimInstance Win32_Process -Filter "Name = 'java.exe'" | Where-Object {
    $_.ExecutablePath -eq $mcpJava -and $_.CommandLine -like "*-jar*$mcpJar*"
  } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
  Start-Sleep -Seconds 2
  try {
    Remove-Item -LiteralPath $privateDir -Recurse -Force -ErrorAction Stop
  } catch {
    Stop-Install "AIVane is still running from an earlier setup. Quit AIVane from its icon in the system tray, then run this again."
  }
}

# What is installed now?
$appDir = Get-AppDir
$exe = Join-Path $appDir 'AIVane.exe'
$installedVersion = $null
if (Test-Path -LiteralPath $exe) {
  $entry = Get-ItemProperty -Path $UninstallKey -ErrorAction SilentlyContinue
  if ($entry) { $installedVersion = ConvertTo-ReleaseVersion $entry.DisplayVersion }
  if (-not $installedVersion) { $installedVersion = ConvertTo-ReleaseVersion (Get-Item -LiteralPath $exe).VersionInfo.ProductVersion }
}

# Which installer is the newest? Read the redirect without downloading.
try {
  $request = [Net.HttpWebRequest]::Create($LatestUrl)
  $request.Method = 'GET'
  $request.AllowAutoRedirect = $false
  $request.UserAgent = 'aivane-agent-install'
  $response = $request.GetResponse()
  $location = $response.Headers['Location']
  $response.Close()
} catch {
  if (Test-Path -LiteralPath $exe) {
    $location = $null
    Write-Output "Could not check for a newer AIVane ($($_.Exception.Message)); keeping the installed version."
  } else {
    Stop-Install "Could not reach aivane.net ($($_.Exception.Message)). Check the internet connection and run this again, or $Manual."
  }
}

$needInstall = -not (Test-Path -LiteralPath $exe)
$installerUrl = $null
$latestVersion = $null
if ($location) {
  $installerUrl = (New-Object System.Uri -ArgumentList ([Uri]$LatestUrl), $location).AbsoluteUri
  $fileName = [IO.Path]::GetFileName(([Uri]$installerUrl).AbsolutePath)
  if ($fileName -match '^AIVane-(.+)-windows-x64-setup\.exe$') { $latestVersion = ConvertTo-ReleaseVersion $Matches[1] }
  if (-not $needInstall -and $installedVersion -and $latestVersion -and $installedVersion -lt $latestVersion) {
    $needInstall = $true
    Write-Output "Upgrading AIVane $installedVersion to $latestVersion."
  }
}
if (-not $needInstall) {
  Write-Output 'AIVane Desktop is already installed and up to date.'
} elseif (-not $installerUrl) {
  Stop-Install "aivane.net did not name an installer. Run this again later, or $Manual."
}

if ($needInstall) {
  $installer = Join-Path $env:TEMP $fileName
  # The installer is about 250 MB: download with curl.exe (built into Windows 10/11), which resumes and retries
  # after a stalled connection; fall back to Invoke-WebRequest only when curl.exe is missing.
  $curl = Join-Path $env:SystemRoot 'System32\curl.exe'
  if (Test-Path -LiteralPath $installer) { Remove-Item -LiteralPath $installer -Force }
  if (Test-Path -LiteralPath $curl) {
    $ok = $false
    for ($try = 1; $try -le 5 -and -not $ok; $try++) {
      & $curl -fL -sS --retry 5 --retry-delay 2 --connect-timeout 30 --speed-limit 10240 --speed-time 60 -C - -o $installer $installerUrl
      $ok = ($LASTEXITCODE -eq 0)
    }
    if (-not $ok) { Stop-Install "The download failed (curl exit $LASTEXITCODE). Check the internet connection and run this again." }
  } else {
    try {
      Invoke-WebRequest -Uri $installerUrl -OutFile $installer -UseBasicParsing
    } catch {
      Stop-Install "The download failed ($($_.Exception.Message)). Check the internet connection and run this again."
    }
  }

  # Verify the download: published SHA-256 first, otherwise the Windows signature.
  $expected = $null
  try {
    $body = (Invoke-WebRequest -Uri "$installerUrl.sha256" -UseBasicParsing).Content
    if ($body -is [byte[]]) { $body = [Text.Encoding]::ASCII.GetString($body) }
    $expected = ($body.Trim() -split '\s+')[0]
  } catch {
    Write-Output "No published checksum ($($_.Exception.Message)); checking the installer signature instead."
  }
  if ($expected) {
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $installer).Hash
    if ($actual -ne $expected) {
      Remove-Item -LiteralPath $installer -Force
      Stop-Install "The downloaded installer does not match its published checksum. Run this again; if it repeats, $Manual."
    }
  } else {
    $signature = Get-AuthenticodeSignature -LiteralPath $installer
    if ($signature.Status -ne 'Valid') {
      Stop-Install "The installer has no published checksum and no valid signature ($($signature.Status)). $Manual."
    }
  }

  $log = Join-Path $env:TEMP 'AIVane-setup.log'
  $setupArgs = @('/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', "/LOG=`"$log`"")
  $exitCode = Invoke-SetupInUserSession $installer $setupArgs (Get-AppDir)
  if ($null -eq $exitCode) {
    New-Item -ItemType Directory -Force -Path (Get-AppDir) | Out-Null
    $exitCode = (Start-Process -FilePath $installer -ArgumentList $setupArgs -Wait -PassThru).ExitCode
  }
  switch ($exitCode) {
    0 { Write-Output 'AIVane Desktop installed.' }
    30 { Write-Output "AIVane Desktop installed, but Windows did not register its aivane:// links. Everything else works; running the installer again later fixes it. Log: $log" }
    7 { Stop-Install "AIVane is running and did not close for the upgrade (it may be busy or waiting for an answer in its window). Let it finish, then run this again. Log: $log" }
    31 { Stop-Install "Another AI app's connection to AIVane could not be closed for the upgrade. Close the other AI apps that use AIVane, then run this again. Log: $log" }
    { $_ -in 2, 5 } { Stop-Install "Setup was cancelled. Run this again when ready. Log: $log" }
    default { Stop-Install "Setup ended with code $exitCode. Run this again; if it repeats, $Manual. Log: $log" }
  }
}

# Check the installation, then connect the agent.
if (@(Get-PrivateCopies).Count -gt 0) {
  Stop-Install "Windows put AIVane into this AI app's private folder, where your browser and Windows cannot find it. Download AIVane from https://aivane.net/download, install it yourself, then run this again."
}
$appDir = Get-AppDir
$exe = Join-Path $appDir 'AIVane.exe'
if (-not (Test-Path -LiteralPath $exe)) {
  Stop-Install "AIVane.exe was not found in $appDir after setup. Run this again; if it repeats, $Manual."
}
$java = Join-Path $appDir 'resources\bundle\jre\bin\java.exe'
$helper = Join-Path $appDir 'resources\bundle\helper\mcp-server.jar'
if (-not (Test-Path -LiteralPath $java) -or -not (Test-Path -LiteralPath $helper)) {
  Stop-Install 'This AIVane installation has no AI tools connection (for example the Microsoft Store edition). Install the direct download from https://aivane.net/download, then run this again.'
}
& $java -jar $helper --install-config $Client
if ($LASTEXITCODE -ne 0) {
  Stop-Install "AIVane could not update the $Client config (code $LASTEXITCODE; the message above says why). Fix that and run this again, or open AIVane > Settings > AI tools (MCP) and copy the setup for $Client."
}
# Browser extension: open its store page in the user's own browser, never in the agent's built-in browser.
$ChromeStore = 'https://chromewebstore.google.com/detail/gaeifnpdkgmchkdfilibapkdiecaelmg'
$EdgeStore = 'https://microsoftedge.microsoft.com/addons/detail/amieamibkealafbdpndfjnjehadmfbbe'
function Test-AIVaneExtension([string]$UserData, [string[]]$Ids) {
  foreach ($id in $Ids) {
    $found = Get-ChildItem -LiteralPath $UserData -Directory -ErrorAction SilentlyContinue |
      Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName "Extensions\$id") }
    if ($found) { return $true }
  }
  return $false
}
$chromeData = Join-Path $env:LOCALAPPDATA 'Google\Chrome\User Data'
$edgeData = Join-Path $env:LOCALAPPDATA 'Microsoft\Edge\User Data'
if ((Test-AIVaneExtension $chromeData @('gaeifnpdkgmchkdfilibapkdiecaelmg')) -or
    (Test-AIVaneExtension $edgeData @('amieamibkealafbdpndfjnjehadmfbbe', 'gaeifnpdkgmchkdfilibapkdiecaelmg'))) {
  Write-Output 'AIVANE_EXTENSION: installed'
} else {
  $progId = $null
  foreach ($key in 'UserChoiceLatest', 'UserChoice') {
    $choice = Get-ItemProperty "HKCU:\Software\Microsoft\Windows\Shell\Associations\UrlAssociations\https\$key" -ErrorAction SilentlyContinue
    if ($choice -and $choice.ProgId) { $progId = $choice.ProgId; break }
  }
  $browser = $null
  if ($progId -like 'ChromeHTML*') { $browser = 'chrome'; $store = $ChromeStore }
  elseif ($progId -like 'MSEdgeHTM*') { $browser = 'edge'; $store = $EdgeStore }
  if ($browser) {
    # explorer.exe hands the link to the default browser outside the agent's own process or container.
    Start-Process -FilePath (Join-Path $env:SystemRoot 'explorer.exe') -ArgumentList $store
    Write-Output "AIVANE_EXTENSION: opened $browser"
  } else {
    Write-Output 'AIVANE_EXTENSION: open-manually'
  }
}
Write-Output 'AIVANE_INSTALL_OK'
```

If the script fails, give the user its one-line reason in plain words and
nothing else. Do not retry more than once without new information. Never run
the AIVane installer, create its folders or edit its files yourself in another
way: an installer started from an agent app's own commands can land in that
app's private folder, where Windows and the browser cannot find AIVane.

### macOS

Save the script below as `$TMPDIR/aivane-install.sh` and run it with your
agent ID. Wait for it to finish (a first install takes a few minutes):

```bash
bash "$TMPDIR/aivane-install.sh" codex
```

What it does:

- Picks the download for this Mac (`sysctl -n hw.optional.arm64`: Apple
  silicon or Intel).
- Checks whether `AIVane.app` is installed in `/Applications` or
  `~/Applications`. If it is, it upgrades only when the installed version
  (`CFBundleShortVersionString`) is older than the newest release; before
  replacing it, it asks the running app to close normally
  (`AIVane --request-exit`). It never stops AIVane or any other process
  itself.
- Otherwise it downloads the newest DMG from
  `https://aivane.net/downloads/macos/<arm64|x64>/latest`, checks it against
  the published SHA-256 file (or, if none is published, the Gatekeeper
  verdict for the app), copies `AIVane.app` into `/Applications` (or
  `~/Applications` when `/Applications` is not writable) and removes the
  download quarantine flag. No administrator password is needed.
- Runs AIVane's own `--install-config <client>` with the Java bundled in the
  app, which adds or replaces only the `aivane` MCP server entry in your
  config file (Codex `~/.codex/config.toml`, Claude Code `~/.claude.json`,
  Cursor `~/.cursor/mcp.json`), keeps everything else and makes a one-time
  backup.
- Checks whether the AIVane browser extension is already in Chrome or Edge.
  If not, it opens the extension's store page in Google Chrome (or in
  Microsoft Edge when Chrome is not installed), in the user's own browser
  (not your built-in browser, where the extension cannot work). It prints one
  line `AIVANE_EXTENSION: installed`, `AIVANE_EXTENSION: opened chrome|edge`
  or `AIVANE_EXTENSION: open-manually` for step 4.

```bash
#!/bin/bash
# aivane-install.sh: install or upgrade AIVane Desktop on macOS and connect it to one AI agent.
set -u
CLIENT="${1:-}"
case "$CLIENT" in
  codex|claude-code|cursor) ;;
  *) echo "Usage: bash aivane-install.sh codex|claude-code|cursor"; exit 2 ;;
esac

SITE="https://aivane.net"
MANUAL="download AIVane from https://aivane.net/download and install it, then run this script again"
WORK=""
MOUNT=""

fail() {
  echo "AIVANE_INSTALL_FAILED: $1"
  exit 1
}
cleanup() {
  if [ -n "$MOUNT" ]; then hdiutil detach -quiet "$MOUNT" >/dev/null 2>&1; fi
  if [ -n "$WORK" ]; then rm -rf "$WORK"; fi
}
trap cleanup EXIT

# 0.6.29 -> 000000000006000029999999 (a release sorts after its previews); 0.6.29-preview.1 -> ...000001
version_key() {
  local v="$1" core pre a b c
  core="${v%%-*}"
  if [ "$core" != "$v" ]; then pre="${v##*[!0-9]}"; pre="${pre:-0}"; else pre=999999; fi
  IFS=. read -r a b c _ <<< "$core"
  case "${a:-x}${b:-x}${c:-x}" in *[!0-9]*) return 1 ;; esac
  printf '%06d%06d%06d%06d' "$((10#$a))" "$((10#$b))" "$((10#$c))" "$((10#$pre))"
}
version_older() { # true when $1 is older than $2
  local x y
  x=$(version_key "$1") || return 1
  y=$(version_key "$2") || return 1
  [[ "$x" < "$y" ]]
}

[ "$(uname -s)" = "Darwin" ] || fail "This script is for macOS."
if [ "$(sysctl -n hw.optional.arm64 2>/dev/null)" = "1" ]; then ARCH=arm64; else ARCH=x64; fi

# What is installed now?
APP=""
for dir in /Applications "$HOME/Applications"; do
  if [ -d "$dir/AIVane.app" ]; then APP="$dir/AIVane.app"; break; fi
done
INSTALLED=""
if [ -n "$APP" ]; then
  INSTALLED=$(/usr/libexec/PlistBuddy -c 'Print :CFBundleShortVersionString' "$APP/Contents/Info.plist" 2>/dev/null)
fi

# Which DMG is the newest? Read the redirect without downloading.
DMG_URL=$(curl -fsS -o /dev/null -w '%{redirect_url}' "$SITE/downloads/macos/$ARCH/latest" 2>/dev/null)
if [ -z "$DMG_URL" ]; then
  # Fallback: the plain-text hint names the current versioned DMG for each Mac type.
  HINT=$(curl -fsS "$SITE/downloads/macos/latest" 2>/dev/null)
  DMG_URL=$(printf '%s\n' "$HINT" | grep -Eo "(https://aivane\.net)?/downloads/macos/[^[:space:]\"'<>]*-macos-$ARCH\.dmg" | head -n 1)
  case "$DMG_URL" in /*) DMG_URL="$SITE$DMG_URL" ;; esac
fi
LATEST=""
DMG_NAME=""
if [ -n "$DMG_URL" ]; then
  DMG_NAME=$(basename "$DMG_URL")
  case "$DMG_NAME" in
    AIVane-*-macos-$ARCH.dmg) LATEST="${DMG_NAME#AIVane-}"; LATEST="${LATEST%-macos-$ARCH.dmg}" ;;
    *) fail "aivane.net named an unexpected download ($DMG_NAME). $MANUAL." ;;
  esac
fi

if [ -n "$APP" ]; then
  if [ -z "$DMG_URL" ]; then
    echo "Could not check for a newer AIVane; keeping the installed version."
    NEED_INSTALL=0
  elif [ -n "$INSTALLED" ] && version_older "$INSTALLED" "$LATEST"; then
    echo "Upgrading AIVane $INSTALLED to $LATEST."
    NEED_INSTALL=1
  else
    echo "AIVane Desktop is already installed and up to date."
    NEED_INSTALL=0
  fi
else
  [ -n "$DMG_URL" ] || fail "Could not reach aivane.net or find the newest AIVane. Check the internet connection and run this again, or $MANUAL."
  NEED_INSTALL=1
fi

if [ "$NEED_INSTALL" = "1" ]; then
  WORK=$(mktemp -d "${TMPDIR:-/tmp}/aivane-install.XXXXXX") || fail "Could not create a temporary folder."
  DMG="$WORK/$DMG_NAME"
  curl -fL --retry 5 --retry-delay 2 --speed-limit 10240 --speed-time 60 -C - -sS -o "$DMG" "$DMG_URL" || fail "The download failed. Check the internet connection and run this again."

  EXPECTED=$(curl -fsS "$DMG_URL.sha256" 2>/dev/null | awk '{print $1}')
  if [ -n "$EXPECTED" ]; then
    ACTUAL=$(shasum -a 256 "$DMG" | awk '{print $1}')
    [ "$ACTUAL" = "$EXPECTED" ] || fail "The downloaded DMG does not match its published checksum. Run this again; if it repeats, $MANUAL."
  else
    echo "No published checksum; checking the app with Gatekeeper instead."
  fi

  MOUNT="$WORK/mount"
  mkdir -p "$MOUNT"
  hdiutil attach -nobrowse -readonly -quiet -mountpoint "$MOUNT" "$DMG" || { MOUNT=""; fail "macOS could not open the downloaded DMG. Run this again; if it repeats, $MANUAL."; }
  [ -d "$MOUNT/AIVane.app" ] || fail "The DMG does not contain AIVane.app. $MANUAL."
  if [ -z "$EXPECTED" ]; then
    spctl --assess --type execute "$MOUNT/AIVane.app" >/dev/null 2>&1 || fail "The app has no published checksum and Gatekeeper did not accept it. $MANUAL."
  fi

  # Ask a running AIVane to close normally before replacing it. Never kill it.
  if [ -n "$APP" ]; then
    OLD_EXE="$APP/Contents/MacOS/AIVane"
    "$OLD_EXE" --exit-protocol-version >/dev/null 2>&1
    if [ "$?" != "10" ]; then
      pgrep -f "$OLD_EXE" >/dev/null 2>&1 && fail "This AIVane version cannot be closed automatically. Quit AIVane from its menu bar icon (Quit), then run this again."
    else
      "$OLD_EXE" --request-exit >/dev/null 2>&1
      case "$?" in
        0) ;;
        20) fail "The AIVane exit was cancelled, so nothing was replaced. Run this again when you are ready to close AIVane." ;;
        21) fail "AIVane is already closing. Wait a moment, then run this again." ;;
        23) fail "AIVane did not confirm that it closed (it may be waiting for an answer in its window). Answer it, then run this again." ;;
        *) fail "AIVane could not confirm a normal exit, so nothing was replaced. Quit AIVane from its menu bar icon, then run this again." ;;
      esac
    fi
  fi

  if [ -n "$APP" ]; then
    DEST=$(dirname "$APP")
  elif [ -w /Applications ]; then
    DEST=/Applications
  else
    DEST="$HOME/Applications"
  fi
  mkdir -p "$DEST" || fail "Could not create $DEST."
  [ -w "$DEST" ] || fail "$DEST is not writable. Move AIVane.app from the downloaded DMG to Applications yourself, then run this again."

  NEW="$DEST/.AIVane.app.installing"
  OLD="$DEST/.AIVane.app.previous"
  rm -rf "$NEW" "$OLD"
  ditto "$MOUNT/AIVane.app" "$NEW" || { rm -rf "$NEW"; fail "Copying AIVane.app to $DEST failed (is the disk full?). Free some space, then run this again."; }
  if [ -d "$DEST/AIVane.app" ]; then
    mv "$DEST/AIVane.app" "$OLD" || { rm -rf "$NEW"; fail "The installed AIVane.app could not be replaced. Quit AIVane, then run this again."; }
  fi
  if ! mv "$NEW" "$DEST/AIVane.app"; then
    [ -d "$OLD" ] && mv "$OLD" "$DEST/AIVane.app"
    fail "AIVane.app could not be moved into $DEST. Run this again; if it repeats, $MANUAL."
  fi
  rm -rf "$OLD"
  hdiutil detach -quiet "$MOUNT" >/dev/null 2>&1 && MOUNT=""
  xattr -dr com.apple.quarantine "$DEST/AIVane.app" 2>/dev/null
  APP="$DEST/AIVane.app"
  echo "AIVane Desktop installed in $DEST."
fi

# Check the installation, then connect the agent.
JAVA="$APP/Contents/Resources/bundle/jre/bin/java"
HELPER="$APP/Contents/Resources/bundle/helper/mcp-server.jar"
if [ ! -x "$JAVA" ] || [ ! -f "$HELPER" ]; then
  fail "This AIVane installation has no AI tools connection. Install the newest AIVane from https://aivane.net/download, then run this again."
fi
if ! "$JAVA" -jar "$HELPER" --install-config "$CLIENT"; then
  fail "AIVane could not update the $CLIENT config (the message above says why). Fix that and run this again, or open AIVane > Settings > AI tools (MCP) and copy the setup for $CLIENT."
fi
# Browser extension: open its store page in the user's own browser, never in the agent's built-in browser.
has_extension() { # <user data dir> <extension id>
  for dir in "$1"/*/Extensions/"$2"; do [ -d "$dir" ] && return 0; done
  return 1
}
CHROME_DATA="$HOME/Library/Application Support/Google/Chrome"
EDGE_DATA="$HOME/Library/Application Support/Microsoft Edge"
if has_extension "$CHROME_DATA" gaeifnpdkgmchkdfilibapkdiecaelmg \
  || has_extension "$EDGE_DATA" amieamibkealafbdpndfjnjehadmfbbe \
  || has_extension "$EDGE_DATA" gaeifnpdkgmchkdfilibapkdiecaelmg; then
  echo "AIVANE_EXTENSION: installed"
elif open -a "Google Chrome" "https://chromewebstore.google.com/detail/gaeifnpdkgmchkdfilibapkdiecaelmg" 2>/dev/null; then
  echo "AIVANE_EXTENSION: opened chrome"
elif open -a "Microsoft Edge" "https://microsoftedge.microsoft.com/addons/detail/amieamibkealafbdpndfjnjehadmfbbe" 2>/dev/null; then
  echo "AIVANE_EXTENSION: opened edge"
else
  echo "AIVANE_EXTENSION: open-manually"
fi
echo "AIVANE_INSTALL_OK"
```

If the script fails, give the user its one-line reason in plain words and
nothing else. Do not retry more than once without new information.

## 4. Tell the user to restart

The new tools appear only after the agent restarts. Send exactly this kind of
message (use your agent's name), then stop:

> Record & Replay is installed. Restart Codex, then tell me what to record,
> for example "Record me downloading this month's invoice from example.com".
>
> For websites, I opened the AIVane extension page in Chrome. Click
> **Add to Chrome** there, in the profile where you are signed in to those
> sites. Not needed for desktop apps.
>
> If you find it useful, you can star https://github.com/aivanelabs/ai-rpa
> so others can find it.

The star line is a suggestion in this one message only: never star the
repository for the user, open it for them or mention it again later.

Choose the extension paragraph by the script's `AIVANE_EXTENSION:` line:

- `installed`: leave the paragraph out.
- `opened chrome`: as above. `opened edge`: "I opened the AIVane extension
  page in Microsoft Edge. Click **Get** there, ...".
- `open-manually`: "For websites, open this page in Chrome or Edge and add
  the AIVane extension: <link>" with the
  [Chrome Web Store](https://chromewebstore.google.com/detail/gaeifnpdkgmchkdfilibapkdiecaelmg) link. Do not open the
  page in your own built-in browser: an extension installed there does not
  record the user's browser.

On a Mac whose default browser is Safari, add one line: "Safari is not
supported yet; use Chrome or Edge."

Do not add further setup notes. Hints such as "Allow access to file URLs" or
the macOS permissions for recording desktop apps come later, only when a task
first needs them (see the `record-replay` skill).

After the restart, the `record-replay` skill takes over: check that the
`start_recording` tool is present and start recording.

## Other skills in this repository

Install only what the user asked for.

- **Run saved automations from any client, without AIVane Desktop**
  (`computer-automation`): `npx skills add aivanelabs/ai-rpa --skill
  computer-automation` (add `-g -a <agent>` as in step 1), then connect the
  AIVane cloud MCP server `https://app.aivane.net/mcp` for your client as
  described in
  [`skills/computer-automation/references/setup.md`](skills/computer-automation/references/setup.md).
  It needs a free AIVane account, which the user signs in to themselves.
- **Control an Android phone over LAN** (`agent-android`, beta): install the
  CLI with `uv tool install aivane-agent-android` and the skill with
  `npx skills add aivanelabs/ai-rpa --skill agent-android`. The user installs
  the AIVane Android app from https://aivane.net/download, turns on its
  Accessibility service and gives you the phone's address from the app's
  Settings › LAN control › **Copy address** (it is not on the home screen).
  Then check `agent-android --health --url <address>`. Guide:
  [docs/install-agent-android.md](docs/install-agent-android.md).
- **Record phone tasks for Record & Replay**: install Record & Replay as
  above; the user then pairs the phone in AIVane › Devices › Connect phone with
  the code shown in the phone app's Settings › LAN control.
