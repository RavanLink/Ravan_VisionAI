import cv2
import threading
import time
from hand_tracking import HandTracker
from gesture_controller import GestureController

class GestureControlSystem:
    """Main system to run gesture-based computer control"""
    
    def __init__(self, camera_index: int = 0):
        self.camera_index = camera_index
        self.cap = None
        self.hand_tracker = HandTracker()
        self.gesture_controller = GestureController()
        self.running = False
        self.thread = None
        self.frame = None
        self.gesture_info = ""
        
    def start(self):
        """Start the gesture control system"""
        if self.running:
            print("System already running")
            return False
        
        self.cap = cv2.VideoCapture(self.camera_index)
        if not self.cap.isOpened():
            print("Error: Could not open camera")
            return False
        
        # Set camera properties for better performance
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        self.running = True
        self.thread = threading.Thread(target=self._run_loop, daemon=True)
        self.thread.start()
        
        print("Gesture Control System started")
        return True
    
    def _run_loop(self):
        """Main processing loop running in separate thread"""
        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                print("Failed to read frame")
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Process hand gestures
            gesture_data, annotated_frame = self.hand_tracker.process_frame(frame)
            
            # Store frame for display
            self.frame = annotated_frame
            
            # Execute gesture commands
            if gesture_data['gesture_type'] != 'none':
                frame_height, frame_width = frame.shape[:2]
                
                if gesture_data['gesture_type'] == 'move' and gesture_data['position']:
                    x, y = gesture_data['position']
                    self.gesture_controller.move_mouse(x, y, frame_width, frame_height)
                    self.gesture_info = f"Moving - Fingers: {gesture_data['fingers_count']}"
                
                elif gesture_data['gesture_type'] == 'click':
                    self.gesture_controller.click()
                    self.gesture_info = "Click!"
                
                elif gesture_data['gesture_type'] == 'double_click':
                    self.gesture_controller.double_click()
                    self.gesture_info = "Double Click!"
                
                elif gesture_data['gesture_type'] == 'scroll':
                    delta = gesture_data['scroll_delta']
                    self.gesture_controller.scroll(delta)
                    self.gesture_info = f"Scrolling - Delta: {delta}"
            else:
                self.gesture_info = "No gesture detected"
            
            # Add gesture info overlay
            cv2.putText(
                annotated_frame, 
                self.gesture_info, 
                (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, 
                (0, 255, 0), 
                2
            )
            
            # Add instructions
            instructions = [
                "1 Finger: Move cursor",
                "Pinch (1 finger): Click",
                "2 Fingers: Scroll",
                "Press 'q' to quit"
            ]
            y_offset = 60
            for instruction in instructions:
                cv2.putText(
                    annotated_frame,
                    instruction,
                    (10, y_offset),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (255, 255, 255),
                    1
                )
                y_offset += 25
            
            # Small delay to control frame rate
            time.sleep(0.01)
    
    def stop(self):
        """Stop the gesture control system"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=2)
        if self.cap:
            self.cap.release()
        self.hand_tracker.release()
        print("Gesture Control System stopped")
    
    def get_frame(self):
        """Get the current annotated frame"""
        return self.frame
    
    def is_running(self):
        """Check if system is running"""
        return self.running

def main():
    """Run the gesture control system with display window"""
    system = GestureControlSystem()
    
    print("="*50)
    print("Ravan VisionAI - Gesture Control System")
    print("="*50)
    print("\nControls:")
    print("  1 Finger (Index): Move mouse cursor")
    print("  Pinch (Index+Thumb): Click")
    print("  Double Pinch: Double click")
    print("  2 Fingers: Scroll up/down")
    print("\nPress 'q' in the video window to quit")
    print("="*50)
    
    if not system.start():
        print("Failed to start system")
        return
    
    # Display window loop
    try:
        while system.is_running():
            frame = system.get_frame()
            if frame is not None:
                cv2.imshow('Ravan VisionAI - Gesture Control', frame)
            
            # Check for quit command
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    
    finally:
        system.stop()
        cv2.destroyAllWindows()
        print("System shutdown complete")

if __name__ == "__main__":
    main()
