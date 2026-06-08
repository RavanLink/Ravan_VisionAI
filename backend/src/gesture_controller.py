import pyautogui
import numpy as np
from typing import Tuple
import platform

class GestureController:
    """Controls mouse and keyboard based on hand gestures"""
    
    def __init__(self, screen_width: int = None, screen_height: int = None):
        # Get screen dimensions
        if screen_width is None or screen_height is None:
            self.screen_width, self.screen_height = pyautogui.size()
        else:
            self.screen_width = screen_width
            self.screen_height = screen_height
        
        # Movement smoothing
        self.smoothing_factor = 0.5
        self.prev_mouse_x = 0
        self.prev_mouse_y = 0
        
        # Scroll sensitivity
        self.scroll_sensitivity = 1.5
        
        # Safety settings
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.01
        
        print(f"GestureController initialized - Screen: {self.screen_width}x{self.screen_height}")
    
    def map_coordinates(self, hand_x: int, hand_y: int, frame_width: int, frame_height: int) -> Tuple[int, int]:
        """
        Map hand coordinates from camera frame to screen coordinates
        Inverts X-axis for natural mirror-like control
        """
        # Invert X for mirror effect
        screen_x = int(np.interp(hand_x, [0, frame_width], [self.screen_width, 0]))
        screen_y = int(np.interp(hand_y, [0, frame_height], [0, self.screen_height]))
        
        return screen_x, screen_y
    
    def move_mouse(self, hand_x: int, hand_y: int, frame_width: int, frame_height: int):
        """Move mouse cursor based on index finger position with smoothing"""
        screen_x, screen_y = self.map_coordinates(hand_x, hand_y, frame_width, frame_height)
        
        # Apply smoothing to reduce jitter
        smooth_x = int(self.prev_mouse_x + (screen_x - self.prev_mouse_x) * self.smoothing_factor)
        smooth_y = int(self.prev_mouse_y + (screen_y - self.prev_mouse_y) * self.smoothing_factor)
        
        # Clamp to screen boundaries
        smooth_x = max(0, min(self.screen_width - 1, smooth_x))
        smooth_y = max(0, min(self.screen_height - 1, smooth_y))
        
        pyautogui.moveTo(smooth_x, smooth_y)
        
        self.prev_mouse_x = smooth_x
        self.prev_mouse_y = smooth_y
    
    def click(self):
        """Perform a single click"""
        pyautogui.click()
        print("Click performed")
    
    def double_click(self):
        """Perform a double click"""
        pyautogui.doubleClick()
        print("Double click performed")
    
    def scroll(self, delta_y: int):
        """
        Scroll vertically based on hand movement
        Positive delta = scroll up, Negative delta = scroll down
        """
        if abs(delta_y) > 5:  # Minimum threshold to avoid micro-scrolls
            scroll_amount = int(delta_y / 10 * self.scroll_sensitivity)
            if scroll_amount != 0:
                pyautogui.scroll(scroll_amount)
    
    def right_click(self):
        """Perform a right click"""
        pyautogui.rightClick()
        print("Right click performed")
