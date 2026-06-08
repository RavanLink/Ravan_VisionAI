@echo off
echo ========================================
echo Ravan VisionAI - Dependency Verification
echo ========================================
echo.

if not exist "venv" (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first
    echo.
    pause
    exit /b 1
)

call venv\Scripts\activate.bat

echo Testing Python imports...
echo.

python -c "import cv2; print('✓ OpenCV (cv2) - OK')" 2>nul || echo "✗ OpenCV (cv2) - FAILED"
python -c "import mediapipe; print('✓ MediaPipe - OK')" 2>nul || echo "✗ MediaPipe - FAILED"
python -c "import pyautogui; print('✓ PyAutoGUI - OK')" 2>nul || echo "✗ PyAutoGUI - FAILED"
python -c "import numpy; print('✓ NumPy - OK')" 2>nul || echo "✗ NumPy - FAILED"
python -c "import fastapi; print('✓ FastAPI - OK')" 2>nul || echo "✗ FastAPI - FAILED"
python -c "import uvicorn; print('✓ Uvicorn - OK')" 2>nul || echo "✗ Uvicorn - FAILED"

echo.
echo ========================================
echo.
echo If you see any FAILED messages above:
echo   1. Make sure you ran setup.bat
echo   2. Check your internet connection
echo   3. Try running: pip install -r requirements.txt
echo.
echo ========================================
pause
