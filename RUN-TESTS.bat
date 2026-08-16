@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo        PQC MIGRATION LAB TESTS
echo ==========================================
echo.

docker compose run --rm test
if errorlevel 1 (
    echo.
    echo Some tests failed. That may be expected while you are completing the migration.
) else (
    echo.
    echo All tests passed.
)

echo.
pause
