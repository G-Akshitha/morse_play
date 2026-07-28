# ==============================================================================
# MODULE 2: HAND DETECTION MODULE
# ==============================================================================

import cv2
import mediapipe as mp
#from mediapipe.python.solutions.hands import Hands

class HandStructureEngine:
    def __init__(self):
        """Initializes the MediaPipe Hands model pipeline directly."""
        # Instantiating the class directly without accessing mp.solutions
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        '''self.hands = Hands(
            max_num_hands=1,               
            min_detection_confidence=0.7,   
            min_tracking_confidence=0.7    
        )'''

    def get_finger_states(self, frame):
        """
        Processes a raw BGR image frame from the webcam.
        Returns a 5-digit tuple (e.g., (0, 1, 0, 0, 0)) representing finger extensions.
        """
        # Converting BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        
        # Default fallback state: all fingers closed/curled
        finger_states = [0, 0, 0, 0, 0]
        
        if results.multi_hand_landmarks:
            # Isolate the landmark matrix array for the first detected hand
            hand_landmarks = results.multi_hand_landmarks[0]
            pts = hand_landmarks.landmark
            
            # 1. EVALUATING THUMB STATE (Horizontal Axis Evaluation)
            if abs(pts[4].x - pts[5].x) > 0.04:
                finger_states[0] = 1 # Thumb is open
                
            # 2. EVALUATING THE FOUR FINGERS (Vertical Axis Evaluation)
            if pts[8].y < pts[6].y:    # Index Finger: Tip (8) vs Lower Joint (6)
                finger_states[1] = 1
            if pts[12].y < pts[10].y:  # Middle Finger: Tip (12) vs Lower Joint (10)
                finger_states[2] = 1
            if pts[16].y < pts[14].y:  # Ring Finger: Tip (16) vs Lower Joint (14)
                finger_states[3] = 1
            if pts[20].y < pts[18].y:  # Pinky Finger: Tip (20) vs Lower Joint (18)
                finger_states[4] = 1
                
        return tuple(finger_states)
