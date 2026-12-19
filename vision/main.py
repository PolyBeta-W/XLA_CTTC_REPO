import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print(f"Không thể mở WebCAM")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        break
    cv2.imshow("WebCAM", frame)
    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
