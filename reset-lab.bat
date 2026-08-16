@echo off
setlocal
cd /d "%~dp0"

echo This will discard uncommitted changes to app\app.py and app\crypto.py.
choice /C YN /M "Continue"
if errorlevel 2 goto :cancel

git restore --source=HEAD -- app\app.py app\crypto.py
if errorlevel 1 (
    echo.
    echo Reset failed. Make sure Git is installed and this is a Git repository.
    pause
    exit /b 1
)

echo.
echo Lab reset to the committed starter state.
goto :end

:cancel
echo Reset cancelled.

:end
