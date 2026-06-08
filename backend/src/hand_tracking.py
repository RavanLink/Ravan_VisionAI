import cv2
import mediapipe as mp
import numpy as np
import time
from typing import Optional, Tuple, List

class HandTracker:
    """Hand tracking system using MediaPipe for gesture recognition"""
    
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        
        # Gesture state tracking
        self.prev_index_tip = None
        self.prev_time = time.time()
        self.click_cooldown = 0.5  # seconds between clicks
        self.last_click_time = 0
        self.double_click_threshold = 0.3  # seconds for double click
        self.last_single_click_time = 0
        self.prev_scroll_y = None
        
    def count_fingers(self, landmarks, hand_label: str) -> int:
        """Count the number of extended fingers"""
        fingers = []
        
        # Thumb (different logic for left/right hand)
        if hand_label == "Right":
            if landmarks[4].x < landmarks[3].x:
                fingers.append(1)
            else:
                fingers.append(0)
        else:
            if landmarks[4].x > landmarks[3].x:
                fingers.append(1)
            else:
                fingers.append(0)
        
        # Other fingers
        finger_tips = [8, 12, 16, 20]
        finger_pips = [6, 10, 14, 18]
        
        for tip, pip in zip(finger_tips, finger_pips):
            if landmarks[tip].y < landmarks[pip].y:
                fingers.append(1)
            else:
                fingers.append(0)
        
        return sum(fingers)
    
    def get_finger_tip_position(self, landmarks, finger_id: int, frame_shape: Tuple) -> Tuple[int, int]:
        """Get the pixel coordinates of a finger tip"""
        h, w, _ = frame_shape
        landmark = landmarks[finger_id]
        x = int(landmark.x * w)
        y = int(landmark.y * h)
        return x, y
    
    def detect_pinch(self, landmarks, frame_shape: Tuple) -> bool:
        """Detect if index finger and thumb are pinched (for click gesture)"""
        index_tip = landmarks[8]
        thumb_tip = landmarks[4]
        
        # Calculate distance between index and thumb tips
        distance = np.sqrt(
            (index_tip.x - thumb_tip.x)**2 + 
            (index_tip.y - thumb_tip.y)**2
        )
        
        # If distance is small, it's a pinch
        return distance < 0.05
    
    def process_frame(self, frame: np.ndarray) -> dict:
        """
        Process a video frame and detect hand gestures
        
        Returns:
            dict with gesture information:
            - gesture_type: 'move', 'scroll', 'click', 'double_click', 'none'
            - position: (x, y) coordinates
            - fingers_count: number of extended fingers
            - scroll_delta: scroll amount (if scrolling)
        """
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frame_rgb)
        
        gesture_data = {
            'gesture_type': 'none',
            'position': None,
            'fingers_count': 0,
            'scroll_delta': 0,
            'landmarks': None
        }
        
        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]
            hand_label = results.multi_handedness[0].classification[0].label
            
            # Draw hand landmarks on frame
            self.mp_drawing.draw_landmarks(
                frame, 
                hand_landmarks, 
                self.mp_hands.HAND_CONNECTIONS
            )
            
            landmarks = hand_landmarks.landmark
            fingers_count = self.count_fingers(landmarks, hand_label)
            gesture_data['fingers_count'] = fingers_count
            gesture_data['landmarks'] = landmarks
            
            # Get index finger tip position (landmark 8)
            index_x, index_y = self.get_finger_tip_position(landmarks, 8, frame.shape)
            gesture_data['position'] = (index_x, index_y)
            
            current_time = time.time()
            
            # ONE FINGER: Mouse movement
            if fingers_count == 1:
                gesture_data['gesture_type'] = 'move'
                
                # Check for pinch gesture (double click simulation)
                if self.detect_pinch(landmarks, frame.shape):
                    if current_time - self.last_click_time > self.click_cooldown:
                        # Check if it's a double click
                        if current_time - self.last_single_click_time < self.double_click_threshold:
                            gesture_data['gesture_type'] = 'double_click'
                            self.last_single_click_time = 0
                        else:
                            gesture_data['gesture_type'] = 'click'
                            self.last_single_click_time = current_time
                        
                        self.last_click_time = current_time
            
            # TWO FINGERS: Scroll
            elif fingers_count == 2:
                gesture_data['gesture_type'] = 'scroll'
                
                # Use middle finger tip (landmark 12) for scroll reference
                middle_x, middle_y = self.get_finger_tip_position(landmarks, 12, frame.shape)
                
                if self.prev_scroll_y is not None:
                    # Calculate scroll delta
                    delta_y = self.prev_scroll_y - middle_y
                    gesture_data['scroll_delta'] = delta_y
                
                self.prev_scroll_y = middle_y
            else:
                self.prev_scroll_y = None
        
        return gesture_data, frame
    
    def release(self):
        """Release resources"""
        self.hands.close()
