# Install Record & Replay for Windows (instructions for AI agents)

You are an AI agent (Codex, Claude Code or Cursor) on Windows, and the user
asked you to install Record & Replay from this repository. Record & Replay is
provided by the AIVane plugin: AIVane Desktop records a task once and replays
it on this computer, so later runs are fast and use no tokens. It is not a
built-in feature of your agent; do not describe it as one.

Do every step yourself. The user only restarts the agent at the end. Do not
show the user commands, paths or setup notes unless a step fails.

Requirements: Windows 10 or 11 (x64), internet access. On macOS or Linux,
stop and point the user to "Other ways to connect" in the
[README](README.md#other-ways-to-connect) instead.

If your sandbox blocks network access or writing outside the workspace, ask
the user to approve the commands below: they download from `aivane.net`,
write to `%TEMP%`, `%LOCALAPPDATA%\Programs\AIVane` and your own MCP config
file, and nothing else.

## 1. Install the skills

Pick your agent ID: `codex`, `claude-code` or `cursor`. Install both skills
globally (Node.js 18+ required):

```powershell
npx -y skills add aivanelabs/ai-rpa -g -a codex -y -s record-replay computer-automation
```

Replace `codex` with your agent ID. If `npx` is not available, copy the two
folders `skills/record-replay` and `skills/computer-automation` of this
repository (download
`https://github.com/aivanelabs/ai-rpa/archive/refs/heads/main.zip` if you have
no checkout) into your agent's user skills folder:

| Agent | User skills folder |
| --- | --- |
| Codex | `%USERPROFILE%\.agents\skills\` |
| Claude Code | `%USERPROFILE%\.claude\skills\` |
| Cursor | `%USERPROFILE%\.cursor\skills\` |

Skip this step when the skills are already installed, for example through the
Codex or Claude Code plugin from this repository.

## 2-3. Install AIVane Desktop and connect it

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
- Checks that `AIVane.exe` exists, then runs AIVane's own
  `--install-config <client>`, which adds or replaces only the `aivane` MCP
  server entry in your config file (Codex `%USERPROFILE%\.codex\config.toml`,
  Claude Code `%USERPROFILE%\.claude.json`, Cursor
  `%USERPROFILE%\.cursor\mcp.json`), keeps everything else and makes a
  one-time backup.
- Ends with the line `AIVANE_INSTALL_OK`, or `AIVANE_INSTALL_FAILED: <reason
  and next step>`.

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

function Get-AppDir {
  $entry = Get-ItemProperty -Path $UninstallKey -ErrorAction SilentlyContinue
  if ($entry -and $entry.InstallLocation) { return $entry.InstallLocation.TrimEnd('\') }
  return $DefaultAppDir
}

if ([Environment]::OSVersion.Platform -ne 'Win32NT' -or -not [Environment]::Is64BitOperatingSystem) {
  Stop-Install 'AIVane Desktop needs 64-bit Windows 10 or 11.'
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
  try {
    Invoke-WebRequest -Uri $installerUrl -OutFile $installer -UseBasicParsing
  } catch {
    Stop-Install "The download failed ($($_.Exception.Message)). Check the internet connection and run this again."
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
  $setup = Start-Process -FilePath $installer -ArgumentList '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', "/LOG=`"$log`"" -Wait -PassThru
  switch ($setup.ExitCode) {
    0 { Write-Output 'AIVane Desktop installed.' }
    30 { Write-Output "AIVane Desktop installed, but Windows did not register its aivane:// links. Everything else works; running the installer again later fixes it. Log: $log" }
    7 { Stop-Install "AIVane is running and did not close for the upgrade (it may be busy or waiting for an answer in its window). Let it finish, then run this again. Log: $log" }
    31 { Stop-Install "Another AI app's connection to AIVane could not be closed for the upgrade. Close the other AI apps that use AIVane, then run this again. Log: $log" }
    { $_ -in 2, 5 } { Stop-Install "Setup was cancelled. Run this again when ready. Log: $log" }
    default { Stop-Install "Setup ended with code $($setup.ExitCode). Run this again; if it repeats, $Manual. Log: $log" }
  }
}

# Check the installation, then connect the agent.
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
Write-Output 'AIVANE_INSTALL_OK'
```

If the script fails, give the user its one-line reason in plain words and
nothing else. Do not retry more than once without new information.

## 4. Tell the user to restart

The new tools appear only after the agent restarts. Send exactly this kind of
message (use your agent's name), then stop:

> Record & Replay is installed. Restart Codex, then tell me what to record,
> for example "Record me downloading this month's invoice from example.com".
>
> For websites, add the AIVane extension to the browser you use: open
> [Chrome Web Store](https://chromewebstore.google.com/detail/gaeifnpdkgmchkdfilibapkdiecaelmg)
> (Edge: [Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/amieamibkealafbdpndfjnjehadmfbbe)),
> click **Add**, in the browser profile where you are signed in to those
> sites. Not needed for Windows apps.

Do not add further setup notes. Hints such as "Allow access to file URLs" come
later, only when a task first needs them (see the `record-replay` skill).

After the restart, the `record-replay` skill takes over: check that the
`start_recording` tool is present and start recording.
