$root = $PSScriptRoot
New-Item -ItemType Directory -Force -Path "$root\data" | Out-Null
Start-Process python -ArgumentList "-u","main.py","monitor" `
    -WorkingDirectory $root `
    -WindowStyle Hidden `
    -RedirectStandardOutput "$root\data\monitor.log" `
    -RedirectStandardError "$root\data\monitor_err.log"
Write-Host "Monitor started in background."
Write-Host "Logs: $root\data\monitor.log"
