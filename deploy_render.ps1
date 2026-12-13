$ErrorActionPreference = "Stop"
Set-Location "C:\hosting\skillscontinua_hosting"

$hookLine = Get-Content ".env" -ErrorAction SilentlyContinue | Where-Object { $_ -match "^RENDER_DEPLOY_HOOK=(.+)$" } | Select-Object -First 1
if (-not $hookLine) {
    Write-Host "[ERR] RENDER_DEPLOY_HOOK not set in .env yet." -ForegroundColor Red
    exit 1
}
$hookUrl = ($hookLine -split "=", 2)[1].Trim()

Write-Host "Triggering Render deploy via Deploy Hook..." -ForegroundColor Cyan
$resp = Invoke-RestMethod -Method Post -Uri $hookUrl
Write-Host "[OK] Render queued deploy: $($resp | ConvertTo-Json -Compress)" -ForegroundColor Green

$baseUrl = "https://skillscontinua-hosting.onrender.com"
for ($i = 1; $i -le 18; $i++) {
    Start-Sleep -Seconds 20
    try {
        $r = Invoke-WebRequest -Uri "$baseUrl/vocational/small-engine-generator-t1/" -UseBasicParsing -TimeoutSec 25 -ErrorAction Stop
        if ($r.StatusCode -eq 200) {
            $mEng = [regex]::Match($r.Content, '/vocational/small-engine-generator-t1/lesson/(\d+)/')
            $engLessonUrl = if ($mEng.Success) { "$baseUrl$($mEng.Value)" } else { "" }
            $engSimOk = if ($engLessonUrl) { ((Invoke-WebRequest -Uri $engLessonUrl -UseBasicParsing -TimeoutSec 25 -ErrorAction Stop).Content -match 'sc-engine-sim') } else { $false }
            Write-Host "[200] Small-Engine & Generator Course Live: $baseUrl/vocational/small-engine-generator-t1/" -ForegroundColor Green
            Write-Host "[200] Small-Engine Tune-Up Simulator Live ($engLessonUrl): $engSimOk" -ForegroundColor Green
            exit 0
        }
    } catch {
        Write-Host "Poll $i/18: Building & deploying on Render..." -ForegroundColor Yellow
    }
}
Write-Host "[WARN] Deploy still building; re-run .\deploy_render.ps1 or check Render Logs." -ForegroundColor Yellow
