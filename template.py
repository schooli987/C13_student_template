import cv2
import time

# -----------------------------
# 1. Capture Background
# -----------------------------
cap = cv2.VideoCapture(0)
time.sleep(2)  # wait for camera to initialize

print("Capturing background... please move out of frame!")
for i in range(60):   # take multiple frames for stability
    ret, background = cap.read()
    if not ret:
        continue
    background = cv2.flip(background, 1)

print("Background captured successfully!")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame,1)


    cv2.imshow("Invisibility Cloak", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
