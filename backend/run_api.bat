@echo off
echo Starting Ravan VisionAI API Server...
echo.

if not exist "venv" (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

call venv\Scripts\activate.bat

echo Starting FastAPI server...
echo API will be available at http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo Press Ctrl+C to stop
echo.

cd src
python api.py

pause
