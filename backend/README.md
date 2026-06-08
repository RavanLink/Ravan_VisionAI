# Ravan VisionAI - Backend

Python backend for Ravan VisionAI with hand gesture-based computer control system.

## Features

- **Hand Gesture Recognition**: Real-time hand tracking using MediaPipe
- **Mouse Control**: Control cursor with index finger
- **Click Gestures**: Single and double click with pinch gesture
- **Scroll Control**: Two-finger gesture for scrolling up/down
- **FastAPI Server**: REST API and WebSocket support for frontend integration

## Gesture Controls

| Gesture | Action |
|---------|--------|
| 1 Finger (Index) | Move mouse cursor |
| Pinch (Index + Thumb) | Single click |
| Double Pinch | Double click |
| 2 Fingers | Scroll up/down |

## Installation

### Prerequisites

- Python 3.8 or higher
- Webcam/Camera
- Windows/Linux/macOS

### Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
```

3. Activate virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Standalone Gesture Control (with video window)

Run the main gesture control system with visual feedback:

```bash
cd src
python main.py
```

This will:
- Open your camera
- Display video feed with hand tracking annotations
- Enable gesture-based mouse control
- Press 'q' to quit

### API Server Mode

Run the FastAPI server for frontend integration:

```bash
cd src
python api.py
```

Or using uvicorn:

```bash
cd src
uvicorn api:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at:
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- WebSocket: ws://localhost:8000/ws/video-feed

## API Endpoints

### REST Endpoints

- `GET /` - Root endpoint with server info
- `GET /api/health` - Health check
- `POST /api/gesture-control/start` - Start gesture control
- `POST /api/gesture-control/stop` - Stop gesture control
- `GET /api/gesture-control/status` - Get current status

### WebSocket

- `ws://localhost:8000/ws/video-feed` - Real-time video feed with annotations

## Project Structure

```
backend/
├── src/
│   ├── main.py                 # Standalone gesture control app
│   ├── api.py                  # FastAPI server
│   ├── hand_tracking.py        # MediaPipe hand tracking logic
│   ├── gesture_controller.py   # Mouse/keyboard control
│   └── __init__.py
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Configuration

### Hand Tracking Settings

Edit `hand_tracking.py` to adjust:
- `min_detection_confidence`: Detection sensitivity (default: 0.7)
- `min_tracking_confidence`: Tracking smoothness (default: 0.7)
- `click_cooldown`: Time between clicks (default: 0.5s)
- `double_click_threshold`: Double click timing (default: 0.3s)

### Gesture Controller Settings

Edit `gesture_controller.py` to adjust:
- `smoothing_factor`: Mouse movement smoothness (default: 0.5)
- `scroll_sensitivity`: Scroll speed multiplier (default: 1.5)

## Troubleshooting

### Camera not opening
- Check if camera is being used by another application
- Try changing `camera_index` parameter (0, 1, 2...)

### Poor gesture detection
- Ensure good lighting conditions
- Keep hand clearly visible in frame
- Adjust detection confidence in `hand_tracking.py`

### Mouse movement jittery
- Increase `smoothing_factor` in `gesture_controller.py`
- Ensure stable hand positioning

### Permission issues (Linux/macOS)
```bash
sudo chmod +x src/main.py
```

## Development

### Adding New Gestures

1. Add detection logic in `hand_tracking.py`
2. Add control action in `gesture_controller.py`
3. Update gesture processing in `main.py`

### Testing

Run with debug output:
```bash
python src/main.py --debug
```

## License

MIT License

## Author

Ravan VisionAI Team
