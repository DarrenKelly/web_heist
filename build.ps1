# build.ps1 - Maths Heist WebAssembly Build and Asset Sync Script
param(
    [switch]$Deploy
)

$CdnUrl = "https://storage.googleapis.com/maths-heist/cdn/"
$Bucket = "gs://maths-heist"
$targetDir = "build\web"

Write-Host "Starting Pygbag build process..." -ForegroundColor Cyan
# 1. Build without starting the local server, using self-hosted GCS CDN
python -X utf8 -m pygbag --build --ume_block 0 --cdn $CdnUrl .

Write-Host "`nSyncing external assets for Scoreboard and HTML overlays..." -ForegroundColor Cyan
if (-not (Test-Path -Path $targetDir)) {
    New-Item -ItemType Directory -Path $targetDir | Out-Null
}

# 2. Copy standalone root files (exclude index.html if you want Pygbag's generated index.html)
$rootFiles = @(
    "scoreboard.html",
    "classes.json",
    "favicon.png",
    "Inter-Regular.ttf"
)

foreach ($file in $rootFiles) {
    if (Test-Path $file) {
        Copy-Item -Path $file -Destination "$targetDir\" -Force
        Write-Host " [+] Copied $file" -ForegroundColor Green
    } else {
        Write-Host " [!] Warning: $file not found in root directory." -ForegroundColor Yellow
    }
}

# 3. Copy asset and data directories recursively
$directories = @("img", "data")

foreach ($dir in $directories) {
    if (Test-Path $dir) {
        $destPath = "$targetDir\$dir"
        if (-not (Test-Path -Path $destPath)) {
            New-Item -ItemType Directory -Path $destPath | Out-Null
        }
        Copy-Item -Path "$dir\*" -Destination $destPath -Recurse -Force
        Write-Host " [+] Copied $dir\ and its contents" -ForegroundColor Green
    } else {
        Write-Host " [!] Warning: $dir\ directory not found." -ForegroundColor Yellow
    }
}

# 4. Optional deployment to Google Cloud Storage
if ($Deploy) {
    Write-Host "`nUploading build and CDN assets to $Bucket..." -ForegroundColor Cyan
    if (Test-Path "cdn") {
        gcloud storage cp --recursive .\cdn "$Bucket/"
        gcloud storage objects update "$Bucket/cdn/**/*.wasm" --content-type="application/wasm"
    }
    gcloud storage cp --recursive "$targetDir\*" "$Bucket/"
    Write-Host "Deployment complete!" -ForegroundColor Green
} else {
    Write-Host "`nBuild complete! Assets are synced to $targetDir\." -ForegroundColor Cyan
    Write-Host "To deploy to GCS, run: .\build.ps1 -Deploy" -ForegroundColor DarkGray
    Write-Host "Or test locally with: python -m http.server 8080 --directory build/web" -ForegroundColor White
}