from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import cv2
import base64
import json
import asyncio
from typing import List
from main import GestureControlSystem

app = FastAPI(title="Ravan VisionAI API", version="1.0.0")

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global gesture control system instance
gesture_system = None
active_connections: List[WebSocket] = []

@app.on_event("startup")
async def startup_event():
    """Initialize the gesture control system on startup"""
    global gesture_system
    print("Starting Ravan VisionAI Backend Server...")

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    global gesture_system
    if gesture_system and gesture_system.is_running():
        gesture_system.stop()
    print("Server shutdown complete")

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Ravan VisionAI Backend API",
        "version": "1.0.0",
        "status": "running",
        "gesture_control": gesture_system.is_running() if gesture_system else False
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "gesture_control_active": gesture_system.is_running() if gesture_system else False
    }

@app.post("/api/gesture-control/start")
async def start_gesture_control():
    """Start the gesture control system"""
    global gesture_system
    
    if gesture_system and gesture_system.is_running():
        return JSONResponse(
            status_code=400,
            content={"message": "Gesture control already running"}
        )
    
    try:
        gesture_system = GestureControlSystem()
        if gesture_system.start():
            return {
                "message": "Gesture control started successfully",
                "status": "running"
            }
        else:
            return JSONResponse(
                status_code=500,
                content={"message": "Failed to start gesture control"}
            )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"message": f"Error starting gesture control: {str(e)}"}
        )

@app.post("/api/gesture-control/stop")
async def stop_gesture_control():
    """Stop the gesture control system"""
    global gesture_system
    
    if not gesture_system or not gesture_system.is_running():
        return JSONResponse(
            status_code=400,
            content={"message": "Gesture control not running"}
        )
    
    try:
        gesture_system.stop()
        return {
            "message": "Gesture control stopped successfully",
            "status": "stopped"
        }
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"message": f"Error stopping gesture control: {str(e)}"}
        )

@app.get("/api/gesture-control/status")
async def get_gesture_status():
    """Get current status of gesture control system"""
    if gesture_system:
        return {
            "running": gesture_system.is_running(),
            "gesture_info": gesture_system.gesture_info if hasattr(gesture_system, 'gesture_info') else ""
        }
    return {
        "running": False,
        "gesture_info": ""
    }

@app.websocket("/ws/video-feed")
async def video_feed_websocket(websocket: WebSocket):
    """WebSocket endpoint for streaming video feed with hand tracking annotations"""
    await websocket.accept()
    active_connections.append(websocket)
    
    try:
        while True:
            if gesture_system and gesture_system.is_running():
                frame = gesture_system.get_frame()
                
                if frame is not None:
                    # Encode frame to JPEG
                    _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
                    frame_base64 = base64.b64encode(buffer).decode('utf-8')
                    
                    # Send frame data
                    await websocket.send_json({
                        "type": "frame",
                        "data": frame_base64,
                        "gesture_info": gesture_system.gesture_info
                    })
            
            # Control frame rate
            await asyncio.sleep(0.033)  # ~30 FPS
    
    except WebSocketDisconnect:
        active_connections.remove(websocket)
        print("WebSocket client disconnected")
    except Exception as e:
        print(f"WebSocket error: {e}")
        if websocket in active_connections:
            active_connections.remove(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "api:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
