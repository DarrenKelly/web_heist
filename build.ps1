# build.ps1 - Maths Heist WebAssembly Build and Asset Sync Script
param(
    [switch]$Deploy,
    [switch]$SkipBytecode
)

$ErrorActionPreference = "Stop"

$CdnUrl      = "https://storage.googleapis.com/maths-heist/cdn/0.9.3/"
$Bucket      = "gs://maths-heist"
$projectName = (Get-Item -Path ".").Name
$stageRoot   = "build\stage"
$stageDir    = Join-Path $stageRoot $projectName
$targetDir   = "build\web"
$cacheDir    = "build\web-cache"

# 0. Verify required scoreboard & Firebase config files exist before building
foreach ($req in @("scoreboard.html", "firebase_config.js")) {
    if (-not (Test-Path $req)) {
        throw "Missing required file '$req' in project root. Aborting build."
    }
}

# 1. Clean previous build and Pygbag cache to prevent stale index.html / assets
Write-Host "Cleaning previous build artefacts and cache..." -ForegroundColor Cyan
foreach ($path in @($targetDir, $cacheDir, $stageRoot)) {
    if (Test-Path $path) {
        Remove-Item -Path $path -Recurse -Force
        Write-Host " [-] Removed $path" -ForegroundColor DarkGray
    }
}

# 2. Stage project files into a clean folder preserving the archive name ($projectName)
Write-Host "`nStaging project files into $stageDir..." -ForegroundColor Cyan
New-Item -ItemType Directory -Path $stageDir -Force | Out-Null

robocopy "." "$stageDir" /E /NFL /NDL /NJH /NJS /NC /NS `
    /XD build .git .venv venv __pycache__ cdn .vscode .idea art_src `
    /XF *.tar.gz *.apk *.ps1 .gitignore *.xcf *.psd *.blend *.kra *.zip *.log *.bak | Out-Null

if ($LASTEXITCODE -ge 8) {
    throw "Robocopy failed while staging files (exit code $LASTEXITCODE)."
}

if (Test-Path "$stageDir\data\maps") {
    Get-ChildItem -Path "$stageDir\data\maps" -Include *.png,*.webp,*.jpg,*.jpeg -Recurse | Remove-Item -Force
}

# 3. Compile Python modules to 3.12 .pyc bytecode and strip readable .py source
$pyVer = (python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')").Trim()

if ($SkipBytecode) {
    Write-Host " [!] -SkipBytecode set: packing readable .py source files." -ForegroundColor Yellow
} elseif ($pyVer -ne "3.12") {
    Write-Host " [!] Local Python is $pyVer, but Pygbag WASM runs 3.12. Skipping .pyc compilation to prevent magic-number import errors." -ForegroundColor Yellow
} else {
    Write-Host "Compiling Python modules to 3.12 bytecode (.pyc)..." -ForegroundColor Cyan

    # Move main.py to _heist_entry.py so it can be compiled while leaving a thin launcher for Pygbag
    Move-Item -Path "$stageDir\main.py" -Destination "$stageDir\_heist_entry.py" -Force

    python -X utf8 -m compileall -b -q -f "$stageDir"
    if ($LASTEXITCODE -ne 0) {
        throw "Bytecode compilation failed (exit code $LASTEXITCODE)."
    }

    # Remove all plain-text .py source files from the staged payload
    Get-ChildItem -Path $stageDir -Filter "*.py" -Recurse | Remove-Item -Force

    # Write minimal main.py bootstrapper so Pygbag detects pygame + asyncio wheels
    $launcherCode = @"
import asyncio
import pygame
import _heist_entry


async def main():
    await asyncio.sleep(0)
    await _heist_entry.main()


if __name__ == "__main__":
    asyncio.run(main())
"@
    $utf8NoBom = [System.Text.UTF8Encoding]::new($false)
    [System.IO.File]::WriteAllText((Join-Path (Resolve-Path $stageDir) "main.py"), $launcherCode, $utf8NoBom)
    Write-Host " [+] Compiled modules to .pyc and stripped source .py files." -ForegroundColor Green
}

# 4. Run Pygbag against the staged folder with UME blocking disabled
Write-Host "`nStarting Pygbag build process (--ume_block 0)..." -ForegroundColor Cyan
python -X utf8 -m pygbag --build --ume_block 0 --cdn $CdnUrl "$stageDir"
if ($LASTEXITCODE -ne 0) {
    throw "Pygbag build failed (exit code $LASTEXITCODE)."
}

# Move Pygbag output from staging into build\web and remove temporary staging dir
$stagedWeb = Join-Path $stageDir "build\web"
if (-not (Test-Path $stagedWeb)) {
    throw "Expected Pygbag output directory '$stagedWeb' was not created."
}
New-Item -ItemType Directory -Path $targetDir -Force | Out-Null
Copy-Item -Path "$stagedWeb\*" -Destination $targetDir -Recurse -Force
Remove-Item -Path $stageRoot -Recurse -Force

# 5. Sync external assets for Scoreboard and HTML overlays
Write-Host "`nSyncing external assets for Scoreboard and HTML overlays..." -ForegroundColor Cyan
$rootFiles = @(
    "scoreboard.html",
    "firebase_config.js",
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

$directories = @("img", "data")

foreach ($dir in $directories) {
    if (Test-Path $dir) {
        $destPath = "$targetDir\$dir"
        robocopy "$dir" "$destPath" /E /NFL /NDL /NJH /NJS /NC /NS `
            /XF *.xcf *.psd *.blend *.kra *.zip *.bak | Out-Null
        if ($LASTEXITCODE -ge 8) {
            throw "Robocopy failed syncing $dir (exit code $LASTEXITCODE)."
        }
        Write-Host " [+] Copied $dir\ and its contents" -ForegroundColor Green
    } else {
        Write-Host " [!] Warning: $dir\ directory not found." -ForegroundColor Yellow
    }
}

# 6. Optional deployment to Google Cloud Storage
if ($Deploy) {
    Write-Host "`nUploading build and CDN assets to $Bucket..." -ForegroundColor Cyan
    if (Test-Path "cdn") {
        gcloud storage cp --recursive .\cdn "$Bucket/"
        if ($LASTEXITCODE -ne 0) { throw "GCS CDN upload failed (exit code $LASTEXITCODE)." }

        gcloud storage objects update "$Bucket/cdn/**/*.wasm" --content-type="application/wasm"
        if ($LASTEXITCODE -ne 0) { throw "Failed setting WASM content-type (exit code $LASTEXITCODE)." }
    }

    gcloud storage cp --recursive "$targetDir\*" "$Bucket/"
    if ($LASTEXITCODE -ne 0) { throw "GCS build upload failed (exit code $LASTEXITCODE)." }

    $noCacheNames = @(
        "scoreboard.html",
        "firebase_config.js",
        "index.html",
        "classes.json",
        "$projectName.tar.gz"
    )
    $noCacheUrls = @(
        $noCacheNames |
            Where-Object { Test-Path (Join-Path $targetDir $_) } |
            ForEach-Object { "$Bucket/$_" }
    )

    if ($noCacheUrls.Count -gt 0) {
        Write-Host "Applying no-cache headers to scoreboard and app entry files..." -ForegroundColor Cyan
        gcloud storage objects update @noCacheUrls --cache-control="no-cache, max-age=0"
        if ($LASTEXITCODE -ne 0) { throw "Failed setting no-cache headers (exit code $LASTEXITCODE)." }
    }

    Write-Host "Deployment complete!" -ForegroundColor Green
} else {
    Write-Host "`nBuild complete! Assets are synced to $targetDir\." -ForegroundColor Cyan
    Write-Host "To deploy to GCS, run: .\build.ps1 -Deploy" -ForegroundColor DarkGray
    Write-Host "Or test locally with: python -m http.server 8080 --directory build/web" -ForegroundColor White
}