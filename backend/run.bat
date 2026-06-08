@echo off
echo Starting Ravan VisionAI Gesture Control...
echo.

if not exist "venv" (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

call venv\Scripts\activate.bat

echo Starting gesture control system...
echo Press Ctrl+C to stop
echo.

python src\main.py

pause
