param(
    [ValidateSet("tiny", "base", "small", "medium", "large-v3")]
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
        Write-Host "Creating .venv with the Python launcher..."
        & py -3 -m venv .venv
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
