@echo off
setlocal

if not exist .venv (
    echo Missing .venv. Run setup.bat first.
    exit /b 1
)

call .venv\Scripts\activate.bat
python app.py
