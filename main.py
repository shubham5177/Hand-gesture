import cv2
import numpy as np
try:
    import mediapipe as mp
    if not hasattr(mp, 'solutions'):
        raise ImportError('mediapipe is installed but missing the solutions module. Try reinstalling mediapipe.')
except ImportError as e:
    print('Error importing mediapipe:', e)
    print('Run: pip install --upgrade --force-reinstall mediapipe')
    exit(1)
import pyautogui
import time


# Camera
cap = cv2.VideoCapture(0)


# Use pyautogui to simulate volume key presses (fallback method)
# No setup needed

# Mediapipe setup
mpHands = mp.solutions.hands
hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils

# For smooth control
prev_time = 0
delay = 0.2  # delay to avoid too fast volume change


while True:
    success, img = cap.read()
    if not success:
        print("Failed to read from camera.")
        break
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            lmList = []
            for id, lm in enumerate(handLms.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append((id, cx, cy))

            if len(lmList) != 0:
                # Thumb tip (4) and Index tip (8)
                x1, y1 = lmList[4][1], lmList[4][2]
                x2, y2 = lmList[8][1], lmList[8][2]

                # Draw points and line
                cv2.circle(img, (x1, y1), 10, (255, 0, 0), cv2.FILLED)
                cv2.circle(img, (x2, y2), 10, (255, 0, 0), cv2.FILLED)
                cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 3)

                # Distance
                length = np.hypot(x2 - x1, y2 - y1)
                print(f"Distance between thumb and index: {length}")

                current_time = time.time()

                # Volume control with delay
                if current_time - prev_time > delay:
                    if length < 50:
                        pyautogui.press("volumedown")
                        print("Volume Down")
                        prev_time = current_time
                    elif length > 150:
                        pyautogui.press("volumeup")
                        print("Volume Up")
                        prev_time = current_time

                # Volume percentage display
                volPer = np.interp(length, [20, 200], [0, 100])

                # Volume bar UI
                volBar = np.interp(length, [20, 200], [400, 150])
                cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 3)
                cv2.rectangle(img, (50, int(volBar)), (85, 400), (0, 255, 0), cv2.FILLED)

                cv2.putText(img, f'{int(volPer)} %', (40, 450),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)

            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

    cv2.imshow("Hand Gesture Volume Control", img)

    # Press ESC to exit
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()