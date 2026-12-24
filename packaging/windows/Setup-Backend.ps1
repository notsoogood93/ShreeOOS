param(
    [ValidateSet("tiny", "base", "small", "medium", "large-v3", "large-v3-turbo")]
    [string]$Model = "small"
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$backend = Join-Path $root "backend"

Write-Host ""
Write-Host "ShreeOOS backend setup" -ForegroundColor Cyan
Write-Host "Model: $Model"
Write-Host ""

if (-not (Test-Path (Join-Path $backend "main.py"))) {
    Write-Host "ERROR: backend\main.py was not found." -ForegroundColor Red
    Write-Host "Extract the zip so that the layout is:"
    Write-Host "  $root\backend\main.py"
    Write-Host "  $root\Setup-Backend.ps1"
    exit 1
}

Push-Location $backend
try {
    $launcher = Get-Command py -ErrorAction SilentlyContinue
    if ($launcher) {
        # Prefer a version with published faster-whisper/ctranslate2 wheels.
        # The py launcher may otherwise select a very new Python for which the
        # native wheels do not exist yet.
        $pyArg = $null
        foreach ($candidate in @("-3.12", "-3.11", "-3.10", "-3")) {
            & py $candidate -c "import sys" 2>$null
            if ($LASTEXITCODE -eq 0) {
                $pyArg = $candidate
                break
            }
        }
        if (-not $pyArg) {
            throw "The Python launcher found no Python 3.10-3.12. Install 64-bit Python 3.12 from python.org."
        }
        Write-Host "Creating .venv with py $pyArg..."
        & py $pyArg -m venv .venv
    } else {
        $python = Get-Command python -ErrorAction SilentlyContinue
        if (-not $python) {
            throw "Python 3.11 or 3.12 (64-bit) is required. Install it from https://www.python.org/downloads/windows/ and tick 'Add python.exe to PATH'."
        }
        Write-Host "Creating .venv with python..."
        & python -m venv .venv
    }
    if ($LASTEXITCODE -ne 0) {
        throw "Could not create .venv. Check that Python 3.11/3.12 (64-bit) is installed."
    }

    $venvPython = Join-Path $backend ".venv\Scripts\python.exe"
    if (-not (Test-Path $venvPython)) {
        throw "The virtual environment was created without python.exe. Delete $backend\.venv and retry."
    }

    $pyVersion = & $venvPython -c "import sys; print(str(sys.version_info[0]) + '.' + str(sys.version_info[1]))"
    Write-Host "Using Python $pyVersion"
    if ($pyVersion -eq "3.13" -or $pyVersion -eq "3.14") {
        Write-Host "WARNING: faster-whisper/ctranslate2 may not publish wheels for Python $pyVersion." -ForegroundColor Yellow
        Write-Host "If pip fails, install Python 3.12 from python.org and rerun this script."
    }

    Write-Host "Installing backend dependencies..."
    & $venvPython -m pip install --upgrade pip
    if ($LASTEXITCODE -ne 0) { throw "pip upgrade failed." }
    & $venvPython -m pip install -r requirements.txt -r requirements-model.txt
    if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed. Check your internet connection and retry." }

    Write-Host "Downloading the Whisper model ($Model). This is the large one-time download..."
    & $venvPython scripts\download_model.py --model $Model
    if ($LASTEXITCODE -ne 0) { throw "Model download failed. Check your internet connection and retry." }

    Write-Host ""
    Write-Host "Backend is ready." -ForegroundColor Green
    Write-Host "Reopen LibreOffice Writer and open the ShreeOOS panel."
    Write-Host "The panel starts this backend automatically from:"
    Write-Host "  $backend"
} finally {
    Pop-Location
}
