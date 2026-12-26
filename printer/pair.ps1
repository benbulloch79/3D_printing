# Run interactively, as the same Windows user who runs Codex.
# This helper only saves local printer settings. It never contacts the printer.
$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT') { throw 'Use Windows PowerShell on the printer PC.' }

$folder = Join-Path $env:LOCALAPPDATA 'BambuA1Mcp'
$path = Join-Path $folder 'printer.clixml'
if ((Test-Path -LiteralPath $path) -and
    (Read-Host 'Replace the existing A1 pairing? Type YES to replace') -cne 'YES') { return }

$address = (Read-Host 'Printer local IPv4 address from the A1 Wi-Fi screen').Trim()
$ip = $null
if ($address -notmatch '^(10\.|192\.168\.|172\.(1[6-9]|2[0-9]|3[01])\.)' -or
    $address -notmatch '^\d{1,3}(\.\d{1,3}){3}$' -or
    -not [System.Net.IPAddress]::TryParse($address, [ref]$ip) -or
    $ip.ToString() -ne $address) { throw 'Expected a private IPv4 address.' }

$serial = (Read-Host 'Printer serial number, not the AMS serial').Trim()
if ($serial -notmatch '^[A-Za-z0-9]+$') { throw 'Check the printer serial.' }
$code = Read-Host 'Printer LAN access code (hidden, not your account password)' -AsSecureString
if ($code.Length -eq 0) { throw 'No code entered.' }

# Protect all three fields with the signed-in user's Windows DPAPI key.
$record = [PSCustomObject]@{
    address = ConvertTo-SecureString -String $address -AsPlainText -Force
    serial  = ConvertTo-SecureString -String $serial -AsPlainText -Force
    code    = $code
}
New-Item -ItemType Directory -Path $folder -Force | Out-Null
$record | Export-Clixml -LiteralPath $path
Write-Host 'Saved A1 settings for this Windows user. You can close this window.'
