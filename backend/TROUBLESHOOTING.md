# Ravan VisionAI Backend - Common Issues & Solutions

## CV2 (OpenCV) Import Error

### Problem
```
ImportError: No module named 'cv2'
```
or
```
ModuleNotFoundError: No module named 'cv2'
```

### Solution

**Option 1: Run setup.bat (Recommended)**
```bash
cd D:\Ravan_VisionAI\backend
setup.bat
```

**Option 2: Manual Installation**
```bash
cd D:\Ravan_VisionAI\backend
python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
```

**Option 3: Install OpenCV Only**
```bash
cd D:\Ravan_VisionAI\backend
venv\Scripts\activate.bat
pip install opencv-python==4.9.0.80
```

---

## Verification

### Test if CV2 is installed:

```bash
cd D:\Ravan_VisionAI\backend
test_imports.bat
```

Or manually test:
```bash
python -c "import cv2; print('CV2 Version:', cv2.__version__)"
```

---

## Common Issues

### 1. Virtual Environment Not Activated

**Problem:** Running without activating venv

**Solution:**
```bash
cd D:\Ravan_VisionAI\backend
venv\Scripts\activate.bat
python src\main.py
```

### 2. Dependencies Not Installed

**Problem:** Skipped setup.bat

**Solution:**
```bash
cd D:\Ravan_VisionAI\backend
setup.bat
```
Wait for "Setup complete!" message

### 3. Python Not in PATH

**Problem:** 
```
'python' is not recognized as an internal or external command
```

**Solution:**
1. Download Python from https://python.org
2. During installation, CHECK "Add Python to PATH"
3. Restart computer
4. Run setup.bat again

### 4. Permission Issues

**Problem:** Access denied errors

**Solution:** Run Command Prompt as Administrator
- Right-click Command Prompt
- Select "Run as administrator"
- Navigate to backend folder
- Run setup.bat

---

## Module Import Order Issues

If you get circular import errors, the files import in this order:

1. `gesture_controller.py` - No dependencies (only pyautogui, numpy)
2. `hand_tracking.py` - Depends on cv2, mediapipe, numpy
3. `main.py` - Imports hand_tracking and gesture_controller
4. `api.py` - Imports main

---

## Quick Fix Commands

### Reinstall All Dependencies
```bash
cd D:\Ravan_VisionAI\backend
venv\Scripts\activate.bat
pip uninstall -y opencv-python mediapipe pyautogui numpy fastapi uvicorn
pip install -r requirements.txt
```

### Update pip
```bash
python -m pip install --upgrade pip
```

### Clear pip cache
```bash
pip cache purge
pip install -r requirements.txt
```

---

## Verify Installation

Run this to check all dependencies:

```bash
cd D:\Ravan_VisionAI\backend
python test_dependencies.py
```

Expected output:
```
✓ opencv-python      INSTALLED
✓ mediapipe          INSTALLED
✓ pyautogui          INSTALLED
✓ numpy              INSTALLED
✓ fastapi            INSTALLED
✓ uvicorn            INSTALLED
✓ pillow             INSTALLED
```

---

## Still Having Issues?

1. **Delete venv and start fresh:**
   ```bash
   cd D:\Ravan_VisionAI\backend
   rmdir /s /q venv
   setup.bat
   ```

2. **Check Python version:**
   ```bash
   python --version
   ```
   Should be Python 3.8 or higher

3. **Check pip version:**
   ```bash
   pip --version
   ```

4. **Try alternate OpenCV:**
   ```bash
   pip uninstall opencv-python
   pip install opencv-python-headless
   ```

---

## Error Messages Explained

### "DLL load failed"
- Missing Visual C++ Redistributable
- Download from: https://aka.ms/vs/17/release/vc_redist.x64.exe

### "ImportError: DLL load failed while importing cv2"
- Corrupted OpenCV installation
- Solution: `pip uninstall opencv-python && pip install opencv-python`

### "No module named 'mediapipe'"
- MediaPipe not installed
- Solution: `pip install mediapipe==0.10.9`

### "ModuleNotFoundError: No module named 'pyautogui'"
- PyAutoGUI not installed
- Solution: `pip install pyautogui==0.9.54`

---

## Contact

If still facing issues:
1. Check `README.md`
2. Review `requirements.txt`
3. Ensure internet connection during setup
4. Try running as Administrator

---

**Quick Solution Summary:**

```bash
# මේ commands run කරන්න:
cd D:\Ravan_VisionAI\backend
setup.bat           # Dependencies install කරනවා
test_imports.bat    # Verify කරනවා
run.bat            # Run කරනවා
```

If setup.bat fails, try manual install:
```bash
python -m venv venv
venv\Scripts\activate
pip install opencv-python mediapipe pyautogui numpy fastapi uvicorn pillow
```
