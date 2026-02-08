import cv2
import numpy as np
from mediapipe import solutions
from mediapipe.framework.formats import landmark_pb2

# Initialize MediaPipe Hands
mp_hands = solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = solutions.drawing_utils

# Drawing settings
canvas = None
draw_color = (255, 0, 255)  # Magenta
brush_thickness = 8
eraser_thickness = 40
xp, yp = 0, 0

# Start webcam
cap = cv2.VideoCapture(0)

def fingers_up(hand_landmarks):
    """Detect which fingers are up"""
    tips = [4, 8, 12, 16, 20]
    fingers = []
    
    # Thumb (check x-coordinate)
    fingers.append(hand_landmarks.landmark[tips[0]].x < 
                   hand_landmarks.landmark[tips[0] - 1].x)
    
    # Other fingers (check y-coordinate)
    for i in range(1, 5):
        fingers.append(hand_landmarks.landmark[tips[i]].y < 
                       hand_landmarks.landmark[tips[i] - 2].y)
    return fingers

while True:
    success, img = cap.read()
    if not success:
        break
        
    img = cv2.flip(img, 1)
    
    # Initialize canvas
    if canvas is None:
        canvas = np.zeros_like(img)
    
    # Process hand detection
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)
    
    if results.multi_hand_landmarks:
        for hand_lms in results.multi_hand_landmarks:
            # Get landmark coordinates
            h, w, _ = img.shape
            lm_list = [(int(lm.x * w), int(lm.y * h)) for lm in hand_lms.landmark]
            
            fingers = fingers_up(hand_lms)
            x1, y1 = lm_list[8]  # Index finger tip
            
            # DRAW MODE: Only index finger up
            if fingers[1] and not fingers[2]:
                cv2.circle(img, (x1, y1), 10, draw_color, cv2.FILLED)
                
                if xp == 0 and yp == 0:
                    xp, yp = x1, y1
                
                cv2.line(canvas, (xp, yp), (x1, y1), draw_color, brush_thickness)
                xp, yp = x1, y1
            
            # ERASE MODE: Index + Middle finger up
            elif fingers[1] and fingers[2]:
                cv2.circle(img, (x1, y1), 15, (0, 0, 255), cv2.FILLED)
                cv2.circle(canvas, (x1, y1), eraser_thickness, (0, 0, 0), cv2.FILLED)
                xp, yp = 0, 0
            
            else:
                xp, yp = 0, 0
            
            # Draw hand landmarks
            mp_draw.draw_landmarks(img, hand_lms, mp_hands.HAND_CONNECTIONS)
    
    # Merge canvas with camera feed
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(gray, 20, 255, cv2.THRESH_BINARY_INV)
    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)
    img = cv2.bitwise_and(img, inv)
    img = cv2.bitwise_or(img, canvas)
    
    # Display title
    cv2.putText(img, "Air Writing System", (10, 40), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(img, "ESC to exit | 1 finger: Draw | 2 fingers: Erase", 
                (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    cv2.imshow("Air Writing", img)
    
    # ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
