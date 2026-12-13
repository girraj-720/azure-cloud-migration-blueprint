<#
.SYNOPSIS
    Validates post-migration DNS resolution, TCP port reachability, and HTTP health endpoints.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$TargetsFile,

    [string]$ReportPath = 'reports/validation-report.md'
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path $TargetsFile)) {
    throw "Targets file not found: $TargetsFile"
}

$reportDir = Split-Path -Parent $ReportPath
if ($reportDir -and -not (Test-Path $reportDir)) {
    New-Item -ItemType Directory -Path $reportDir -Force | Out-Null
}

$data = Get-Content -Path $TargetsFile -Raw | ConvertFrom-Json
$results = @()

foreach ($wl in $data.workloads) {
    $dnsOk = $false
    $tcpOk = $false
    $httpStatus = 'N/A'

    if ($wl.host) {
        try {
            [System.Net.Dns]::GetHostAddresses($wl.host) | Out-Null
            $dnsOk = $true
        } catch {
            $dnsOk = $false
        }

        if ($wl.port) {
            $tcpTest = Test-NetConnection -ComputerName $wl.host -Port ([int]$wl.port) -WarningAction SilentlyContinue
            $tcpOk = [bool]$tcpTest.TcpTestSucceeded
        }
    }

    if ($wl.health_url) {
        try {
            $resp = Invoke-WebRequest -Uri $wl.health_url -TimeoutSec 5 -UseBasicParsing
            $httpStatus = [string]$resp.StatusCode
        } catch {
            $httpStatus = 'FAILED'
        }
    }

    $results += [PSCustomObject]@{
        Workload   = $wl.name
        Host       = $wl.host
        Port       = $wl.port
        DnsCheck   = if ($dnsOk) { 'PASS' } else { 'FAIL' }
        TcpCheck   = if ($tcpOk) { 'PASS' } else { 'FAIL' }
        HttpHealth = $httpStatus
    }
}

$lines = @(
    '# Post-Migration Network & Workload Health Validation Report',
    '',
    "- **Generated (UTC):** $((Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ'))",
    '',
    '| Workload | Host | Port | DNS | TCP | HTTP Health |',
    '| --- | --- | --- | --- | --- | --- |'
)

foreach ($row in $results) {
    $lines += "| $($row.Workload) | $($row.Host) | $($row.Port) | $($row.DnsCheck) | $($row.TcpCheck) | $($row.HttpHealth) |"
}

Set-Content -Path $ReportPath -Value ($lines -join "`n") -Encoding UTF8
Write-Host "Validation report written to $ReportPath"
