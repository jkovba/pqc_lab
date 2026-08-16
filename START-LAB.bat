@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo        PQC MIGRATION LAB
echo        Docker Desktop Launcher
echo ==========================================
echo.

echo Checking that Docker Desktop is available...
where docker >nul 2>nul
if errorlevel 1 (
    echo.
    echo Docker was not found.
    echo Please install Docker Desktop and make sure it is running.
    echo.
    echo Docker Desktop: https://www.docker.com/products/docker-desktop/
    pause
    exit /b 1
)

echo.
echo Starting the PQC lab through Docker Compose.
echo The first launch may take several minutes while the lab image is built.
echo.

docker compose up --build -d
if errorlevel 1 (
    echo.
    echo The lab did not start successfully.
    echo Open Docker Desktop and check the Containers and Logs views.
    echo.
    pause
    exit /b 1
)

echo.
echo ==========================================
echo        PQC LAB IS RUNNING
echo ==========================================
echo.
echo Open Docker Desktop -^> Containers.
echo Find the PQC Migration Lab and click its published port.
echo.
echo Or open: http://127.0.0.1:5000

echo.
pause
