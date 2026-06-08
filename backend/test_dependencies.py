#!/usr/bin/env python3
"""
Quick test script to verify all backend components are working
"""

import sys
import importlib.util

def check_module(module_name):
    """Check if a Python module is installed"""
    spec = importlib.util.find_spec(module_name)
    return spec is not None

def main():
    print("="*60)
    print("Ravan VisionAI - Backend Dependency Check")
    print("="*60)
    print()
    
    dependencies = [
        ("cv2", "opencv-python"),
        ("mediapipe", "mediapipe"),
        ("pyautogui", "pyautogui"),
        ("numpy", "numpy"),
        ("fastapi", "fastapi"),
        ("uvicorn", "uvicorn"),
        ("PIL", "pillow"),
    ]
    
    all_installed = True
    
    for module_name, package_name in dependencies:
        if check_module(module_name):
            print(f"✓ {package_name:<20} INSTALLED")
        else:
            print(f"✗ {package_name:<20} MISSING")
            all_installed = False
    
    print()
    print("="*60)
    
    if all_installed:
        print("✅ All dependencies installed successfully!")
        print()
        print("You can now run:")
        print("  - Standalone mode: python src/main.py")
        print("  - API server mode: python src/api.py")
    else:
        print("❌ Some dependencies are missing")
        print()
        print("Please run: pip install -r requirements.txt")
    
    print("="*60)
    
    return 0 if all_installed else 1

if __name__ == "__main__":
    sys.exit(main())
