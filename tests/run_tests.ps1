# Runs every test of this module from a clean checkout (native builds).
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File tests/run_tests.ps1 [-Daomai path\to\daomai.exe]
param([string]$Daomai = 'daomai')
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root
$exe = Join-Path ([IO.Path]::GetTempPath()) 'tigr-checksums-test.exe'
$failed = 0
foreach ($t in 'test_checksums', 'smoke_test') {
    & $Daomai build "tests/$t.tg" --path . -o $exe
    if ($LASTEXITCODE -ne 0) { $failed++; continue }
    & $exe
    if ($LASTEXITCODE -ne 0) { $failed++ }
}
Remove-Item $exe -ErrorAction SilentlyContinue
if ($failed -gt 0) { Write-Host "FAILED: $failed test file(s)"; exit 1 }
Write-Host 'ALL TEST FILES PASSED'