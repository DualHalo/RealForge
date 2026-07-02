@echo off
setlocal

echo.
echo RealForge setup
echo ===============

where python >nul 2>nul
if errorlevel 1 (
    echo Python was not found. Install Python 3.10 or 3.11, then run setup.bat again.
    exit /b 1
)

if not exist .venv (
    echo Creating virtual environment...
    python -m venv .venv
)

call .venv\Scripts\activate.bat
python -m pip install --upgrade pip

echo Installing PyTorch CUDA build for NVIDIA GPUs...
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

echo Installing RealForge dependencies...
pip install -r requirements.txt

if not exist .env (
    copy .env.example .env >nul
    echo Created .env from .env.example
)

if not exist outputs mkdir outputs

echo.
echo Setup complete.
echo Run RealForge with: run.bat
echo.
