import cv2
import numpy as np
import mediapipe as mp

# ✅ Correct imports
from mediapipe.tasks.python.core.base_options import BaseOptions
from mediapipe.tasks.python.vision import HandLandmarker, HandLandmarkerOptions

# ✅ Initialize model
base_options = BaseOptions(model_asset_path="hand_landmarker.task")

options = HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1
)

detector = HandLandmarker.create_from_options(options)

# Webcam
cap = cv2.VideoCapture(0)

canvas = None
prev_x, prev_y = 0, 0
draw_color = (0, 255, 0)  # default green

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)

    if canvas is None:
        canvas = np.zeros_like(img)

    # Convert to RGB
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Convert to MediaPipe Image
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    # Detect hand
    result = detector.detect(mp_image)

    if result.hand_landmarks:
        for hand_landmarks in result.hand_landmarks:

            lmList = []
            h, w, _ = img.shape

            for lm in hand_landmarks:
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append((cx, cy))

            if len(lmList) != 0:
                x1, y1 = lmList[8]   # Index tip
                x2, y2 = lmList[12]  # Middle tip

                # ✌️ Selection Mode
                if y1 < lmList[6][1] and y2 < lmList[10][1]:
                    prev_x, prev_y = 0, 0

                    cv2.putText(img, "Selection Mode", (10, 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

                    # Check top bar
                    if y1 < 100:
                        if 0 < x1 < 100:
                            draw_color = (0, 0, 255)   # Red
                        elif 100 < x1 < 200:
                            draw_color = (0, 255, 0)   # Green
                        elif 200 < x1 < 300:
                            draw_color = (255, 0, 0)   # Blue
                        elif 300 < x1 < 400:
                            draw_color = (0, 255, 255) # Yellow

                # ☝️ Drawing Mode
                elif y1 < lmList[6][1]:
                    cv2.putText(img, "Drawing Mode", (10, 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                    cv2.circle(img, (x1, y1), 10, draw_color, -1)

                    if prev_x == 0 and prev_y == 0:
                        prev_x, prev_y = x1, y1

                    cv2.line(canvas, (prev_x, prev_y), (x1, y1),
                             draw_color, 5)

                    prev_x, prev_y = x1, y1

                else:
                    prev_x, prev_y = 0, 0

    # ✅ Merge canvas with webcam
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(gray, 20, 255, cv2.THRESH_BINARY_INV)
    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)

    img = cv2.bitwise_and(img, inv)
    img = cv2.bitwise_or(img, canvas)

    # ✅ DRAW COLOR BOXES (VERY IMPORTANT POSITION)
    cv2.rectangle(img, (0, 0), (100, 100), (0, 0, 255), -1)     # Red
    cv2.rectangle(img, (100, 0), (200, 100), (0, 255, 0), -1)   # Green
    cv2.rectangle(img, (200, 0), (300, 100), (255, 0, 0), -1)   # Blue
    cv2.rectangle(img, (300, 0), (400, 100), (0, 255, 255), -1) # Yellow

    cv2.imshow("Air Canvas (Python 3.13)", img)

    key = cv2.waitKey(1)

    if key == ord('c'):
        canvas = np.zeros_like(img)

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()