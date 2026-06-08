# Ravan VisionAI

Advanced AI-powered gesture control system with hand tracking for hands-free computer control.

## Project Structure

```
Ravan_VisionAI/
├── frontend/              # React frontend application
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── App.jsx       # Main app
│   │   └── main.jsx      # Entry point
│   ├── package.json
│   └── vite.config.js
├── backend/              # Python backend with gesture control
│   ├── src/
│   │   ├── main.py              # Standalone gesture control
│   │   ├── api.py               # FastAPI server
│   │   ├── hand_tracking.py     # MediaPipe hand tracking
│   │   ├── gesture_controller.py # Mouse/keyboard control
│   │   └── __init__.py
│   ├── requirements.txt
│   ├── setup.bat            # Windows setup script
│   ├── run.bat              # Run standalone mode
│   ├── run_api.bat          # Run API server
│   └── README.md
├── SETUP_GUIDE.md        # Detailed setup instructions
└── README.md             # This file
```

## Features

### Backend (Gesture Control System)
- 🖱️ **Hand-Based Mouse Control**: Control cursor with index finger
- 👆 **Click Gestures**: Pinch to click, double pinch for double click
- 📜 **Scroll Control**: Two-finger gesture for scrolling
- 🎥 **Real-time Hand Tracking**: MediaPipe-powered hand detection
- 🚀 **FastAPI Integration**: REST API and WebSocket support
- 💻 **Cross-platform**: Works on Windows, Linux, macOS

### Frontend
- 📤 **Image Upload**: Drag and drop or browse files
- 📷 **Camera Capture**: Real-time camera access
- 🎯 **Object Detection**: Visual AI analysis integration
- 📊 **Results Display**: Confidence scores and metadata
- 🎨 **Modern UI**: Professional gradient design with Ravan logo
- ⚡ **Responsive**: Mobile and desktop optimized

## Quick Start

### Backend Setup (Python Gesture Control)

1. **Setup Backend Environment**:
```bash
cd backend
setup.bat
```

2. **Run Gesture Control (Standalone Mode)**:
```bash
run.bat
```
This opens a video window with hand tracking. Control your computer with gestures!

**OR**

3. **Run API Server**:
```bash
run_api.bat
```
API available at: http://localhost:8000

### Frontend Setup

1. **Install Dependencies**:
```bash
cd frontend
npm install
```

2. **Start Development Server**:
```bash
npm run dev
```
Visit: http://localhost:3000

## Gesture Controls

| Gesture | Action | Description |
|---------|--------|-------------|
| 👆 **1 Finger** | Move Cursor | Point with index finger to move mouse |
| 🤏 **Pinch** | Click | Touch index finger and thumb together |
| 🤏🤏 **Double Pinch** | Double Click | Pinch twice quickly |
| ✌️ **2 Fingers** | Scroll | Move two fingers up/down to scroll |

## What's Included

### Backend
✅ MediaPipe hand tracking system
✅ Real-time gesture recognition
✅ Mouse and keyboard control (PyAutoGUI)
✅ FastAPI REST API and WebSocket
✅ Smooth cursor movement with jitter reduction
✅ Configurable sensitivity settings

### Frontend
✅ Complete React application with Vite
✅ Professional Ravan logo with gradient effects
✅ Image upload with drag & drop
✅ Camera capture functionality
✅ Results visualization
✅ Loading states and error handling
✅ Fully responsive design
✅ Production-ready build configuration

## API Endpoints

### REST API
- `GET /` - Server info and status
- `GET /api/health` - Health check
- `POST /api/gesture-control/start` - Start gesture control
- `POST /api/gesture-control/stop` - Stop gesture control
- `GET /api/gesture-control/status` - Get current status

### WebSocket
- `ws://localhost:8000/ws/video-feed` - Real-time video stream with hand tracking annotations

## Troubleshooting

If you encounter PowerShell script execution errors, see `SETUP_GUIDE.md` for solutions.

## Tech Stack

**Frontend:**
- React 18
- Vite
- Modern CSS with CSS Variables
- Custom SVG logo and animations

**Backend:**
- Python 3.8+
- FastAPI - High-performance web framework
- MediaPipe - Google's hand tracking solution
- OpenCV - Computer vision library
- PyAutoGUI - Mouse and keyboard control
- NumPy - Numerical computations

## Usage Instructions

### Standalone Gesture Control Mode

1. Run `backend\run.bat`
2. Position yourself in front of the camera
3. Raise your hand (palm facing camera)
4. Use gestures to control your computer:
   - Point with index finger to move cursor
   - Pinch to click
   - Use two fingers and move up/down to scroll
5. Press 'q' in the video window to quit

### API Server Mode

1. Start backend: `backend\run_api.bat`
2. Start frontend: `frontend\npm run dev`
3. Access frontend at http://localhost:3000
4. Backend API at http://localhost:8000
5. API docs at http://localhost:8000/docs

## Configuration

### Adjusting Sensitivity

Edit `backend/src/hand_tracking.py`:
- `min_detection_confidence`: Hand detection sensitivity (default: 0.7)
- `click_cooldown`: Time between clicks (default: 0.5s)
- `double_click_threshold`: Double click timing (default: 0.3s)

Edit `backend/src/gesture_controller.py`:
- `smoothing_factor`: Cursor smoothness (default: 0.5)
- `scroll_sensitivity`: Scroll speed (default: 1.5)

## Troubleshooting

**Camera not opening:**
- Check if another app is using the camera
- Try different camera index in code (0, 1, 2...)

**Poor gesture detection:**
- Ensure good lighting
- Keep hand clearly visible
- Adjust confidence settings

**Jittery cursor:**
- Increase smoothing_factor
- Keep hand steady

## Next Steps

1. ✅ Backend gesture control system - **Complete**
2. ✅ Frontend interface with professional design - **Complete**
3. 🔄 Connect frontend to backend via WebSocket
4. 🔄 Add gesture training/calibration UI
5. 🔄 Deploy as desktop application

## License

MIT License

## Author

Ravan VisionAI Team - Gesture Control Innovation
