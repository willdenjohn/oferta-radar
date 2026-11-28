$root = $PSScriptRoot
Get-Process python -ErrorAction SilentlyContinue | Stop-Process -Force
Start-Sleep -Seconds 1
New-Item -ItemType Directory -Force -Path "$root\data" | Out-Null
Start-Process python -ArgumentList "-u","main.py","monitor" `
    -WorkingDirectory $root `
    -WindowStyle Hidden `
    -RedirectStandardOutput "$root\data\monitor.log" `
    -RedirectStandardError "$root\data\monitor_err.log"
Write-Host "Monitor restarted in background."
Write-Host "Log: $root\data\monitor.log"
