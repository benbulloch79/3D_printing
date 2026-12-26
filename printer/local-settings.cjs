// Node preload for the Windows MCP server. Keep stdout free for MCP messages.
'use strict';
const { execFileSync } = require('node:child_process');
const { join } = require('node:path');

if (process.platform !== 'win32') throw new Error('Use native Windows Node.js for the A1 MCP.');
const shell = join(process.env.SystemRoot, 'System32', 'WindowsPowerShell', 'v1.0', 'powershell.exe');
const readSettings = String.raw`
$ErrorActionPreference = 'Stop'
$pair = Import-Clixml -LiteralPath (Join-Path $env:LOCALAPPDATA 'BambuA1Mcp\printer.clixml')
function Read-LocalA1Field([SecureString]$field) {
    ([System.Net.NetworkCredential]::new('', $field)).Password
}
[PSCustomObject]@{
    address = Read-LocalA1Field $pair.address
    serial = Read-LocalA1Field $pair.serial
    code = Read-LocalA1Field $pair.code
} | ConvertTo-Json -Compress
`;

try {
    const { address, serial, code } = JSON.parse(execFileSync(shell,
        ['-NoLogo', '-NoProfile', '-NonInteractive', '-Command', readSettings],
        { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], windowsHide: true }));
    if (!address || !serial || !code) throw new Error();
    Object.assign(process.env, {
        BAMBU_PRINTER_HOST: address, PRINTER_HOST: address,
        BAMBU_PRINTER_SERIAL: serial, BAMBU_SERIAL: serial,
        BAMBU_PRINTER_ACCESS_TOKEN: code, BAMBU_TOKEN: code,
        BAMBU_PRINTER_MODEL: 'a1', BAMBU_MODEL: 'a1'
    });
} catch {
    throw new Error('A1 local settings unavailable. Run pair.ps1 as your Windows user.');
}
