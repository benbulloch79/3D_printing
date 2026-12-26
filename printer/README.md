---
type: Workflow
title: "Bambu Lab A1 · Windows setup for Codex"
description: "Set up the community Bambu printer MCP for status checks from a Windows PC, with a private local pairing prompt."
tier: reference
owner: shared
sensitivity: public-ok
tags: [bambu-lab, windows, codex, mcp, 3d-printing]
timestamp: "2026-12-26T03:10:00Z"
path: 3D_printing/printer/README.md
url: "https://github.com/benbulloch79/3D_printing/blob/main/printer/README.md"
---
# Check the A1 from Codex on Windows

**Using Linux Mint Cinnamon?** Follow the [Bambu Studio connection guide](linux-mint.md). The PowerShell scripts below are for Windows only.

Open the **3D_printing** repository in Codex on the Windows PC that runs Bambu Studio. Paste this request.

> Read `printer/README.md` and set up the A1 status monitor on this Windows PC. Do the installation and Codex configuration for me. Open the private pairing prompt for me to enter the printer details. Preserve my other settings. Verify that only `get_printer_status` is available from this server and try one status check. Keep printing and device settings under my control.

Have the printer awake. Use the printer's **Wi-Fi / WLAN** and **Device / About** screens to find its local IPv4 address and printer serial number. For the LAN access code, check the printer's network settings or the A1 device's **Settings → Network** in Bambu Handy if available. Use the printer's LAN code, never the Bambu account password. Enter these details only in the separate Windows prompt. Keep them out of chat, screenshots, logs and this **public** repository. [Community server setup guide](https://github.com/DMontgomery40/bambu-printer-mcp/blob/main/docs/SETUP.md)

**You can print now without MCP.** Open [01 Key](../four-primes/A1/01-key.3mf) and [02 Face](../four-primes/A1/02-face.3mf) as projects in Bambu Studio, check the material mapping and follow the [printing notes](../four-primes/README.md).

## Instructions for Codex

### 1. Check the environment

Work in native Windows PowerShell as the current Windows user. If the session uses WSL or a remote machine, locate the Windows-side Codex installation and user config before making changes. Use the Windows host for the steps below. Check that Bambu Studio can see the A1 and that both devices are on a reachable local network. A cloud connection in Studio alone does not prove LAN access.

Use `Get-Command node.exe, npm.cmd` and `node.exe --version`. Prefer the [Node.js 24 LTS Windows distribution](https://nodejs.org/en/download) used by [this MCP's setup guide](https://github.com/DMontgomery40/bambu-printer-mcp/blob/main/docs/SETUP.md). If needed, install Node from the official distribution with the user's approval. Reopen the shell after a PATH change.

Check the user's existing Codex MCP configuration for an A1 connection before adding a second one. Review [bambu-printer-mcp](https://github.com/DMontgomery40/bambu-printer-mcp), [pair.ps1](pair.ps1) and [local-settings.cjs](local-settings.cjs). This is community software with a package installation script. It receives the LAN code when running. The Codex tool allowlist limits what Codex can invoke through MCP. It does not sandbox the software or turn a printer credential into a read-only credential.

### 2. Install locally and pair privately

From the repository root, run these commands in the same PowerShell session. The pinned package goes into its own folder outside the checkout. Do not put credentials in the command or create an `.env` file in this repo.

```powershell
$ErrorActionPreference = 'Stop'
$local = Join-Path $env:LOCALAPPDATA 'BambuA1Mcp'
$node = (Get-Command node.exe -ErrorAction Stop).Source
New-Item -ItemType Directory -Path $local -Force | Out-Null
Copy-Item -LiteralPath '.\printer\local-settings.cjs' -Destination $local
Copy-Item -LiteralPath '.\printer\pair.ps1' -Destination $local
Push-Location $local
try {
    npm.cmd install --prefix $local --save-exact --no-fund --no-audit bambu-printer-mcp@1.1.136
    if ($LASTEXITCODE -ne 0) { throw 'MCP installation failed.' }
} finally {
    Pop-Location
}
$entry = Join-Path $local 'node_modules\bambu-printer-mcp\dist\index.js'
if (-not (Test-Path -LiteralPath $entry)) { throw 'Missing MCP entry point.' }
$preload = Join-Path $local 'local-settings.cjs'
$pair = Join-Path $local 'pair.ps1'
Start-Process -FilePath powershell.exe -ArgumentList "-NoProfile -NoExit -File `"$pair`""
```

Let the user type into that separate console. The code field masks input. Wait for the saved-settings message. Confirm only that `Test-Path (Join-Path $local 'printer.clixml')` succeeds. If the window cannot be opened, have the user run the pairing helper in their own Windows terminal. Respect device policy if a script is blocked. Do not relax execution policy or firewall protection.

The helper stores all three fields as Windows-protected SecureStrings for this user on this PC. The local Node preload decrypts them at launch and passes the values to the server in its process environment. Do not run the preload by itself to print or debug the environment. Local software running as the same user can still access those values. [Microsoft's Windows credential export documentation](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/export-clixml?view=powershell-5.1)

### 3. Register exactly one tool

Find the active **user** Codex configuration. Use the Codex settings editor or `config.toml` under the active Codex home, normally `%USERPROFILE%\.codex` unless `CODEX_HOME` is set. Back up the file in the same private directory. Preserve other settings and any existing registrations. Merge this block once, replacing the example paths with the absolute paths in `$node`, `$local`, `$preload` and `$entry` above. TOML single-quoted strings preserve backslashes. No variables or placeholders should remain.

```toml
[mcp_servers.bambu_a1]
command = 'C:\Program Files\nodejs\node.exe'
cwd = 'C:\Users\YOUR_USER\AppData\Local\BambuA1Mcp'
args = [
  '--require',
  'C:\Users\YOUR_USER\AppData\Local\BambuA1Mcp\local-settings.cjs',
  'C:\Users\YOUR_USER\AppData\Local\BambuA1Mcp\node_modules\bambu-printer-mcp\dist\index.js'
]
enabled_tools = ["get_printer_status"]
startup_timeout_sec = 30
tool_timeout_sec = 45
```

The repository has no live printer configuration. Keep this block local. Register the allowlist from the start. Avoid a second unrestricted registration. [Codex configuration reference](https://developers.openai.com/codex/config-reference/)

### 4. Verify and stop

1. If the CLI is available, run `codex mcp get bambu_a1 --json` and check that `enabled_tools` contains exactly `get_printer_status`. Confirm the working directory, executable and both helper paths. Inspect only this entry.
2. Reload Codex's MCP connections or reopen Codex in a fresh session if needed. If a restart interrupts setup, the user can say **“Finish step 4 of printer/README.md.”**
3. Inspect the tools Codex exposes for this server. If any other tool is enabled, disable the registration and fix the allowlist first. Call `get_printer_status` once using the configured defaults, with no address or credential arguments. Confirm that it reports a connected printer, and compare its state with Bambu Studio. Report only connection success, printer state and progress if available. Treat disconnected or empty responses as unverified. Registration alone does not prove a working connection.
4. Leave sending files, starting or changing print jobs, camera access, motion, heat, settings and firmware alone. Use Bambu Studio for printing.

## If the A1 does not respond

- Confirm the printer's current address on its screen. From the Windows PC, check only that address with `Test-NetConnection -ComputerName <printer-IP> -Port 8883 -InformationLevel Quiet`. This tests reachability of the local MQTT service. A successful TCP connection does not identify or authenticate the printer.
- Check for guest Wi-Fi isolation, a VPN blocking LAN access, or a changed DHCP lease. Re-run the private pairing helper for a changed address or code. Avoid repeated authentication attempts.
- Firmware and connection mode matter. Stop before enabling LAN Only or Developer Mode. LAN Only can interrupt cloud and Handy access. Developer Mode changes which third-party connections are allowed. Explain the tradeoff to the owner first. If the required local interface is unavailable, keep using Bambu Studio. [Bambu's authorization guidance](https://blog.bambulab.com/updates-and-third-party-integration-with-bambu-connect/) · [Server troubleshooting](https://github.com/DMontgomery40/bambu-printer-mcp/blob/main/docs/SETUP.md)
- To turn off the integration, set `enabled = false` in this server block and restart Codex. To uninstall, remove just that block and, after confirming the folder contains only this setup, remove the local BambuA1Mcp folder and its saved pairing file.
