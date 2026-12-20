import cv2
# Khai bao cap (capture)
cap = cv2.VideoCapture(0)
# Neu cap khong nhan nhan duoc anh -> exit chuong trinh
if not cap.isOpened():
    exit()
# cap nhan duoc anh -> vao vong lap
while True:
    # Khai bao ret (return) va frame (khung hinh) de doc khung hinh cap lay duoc
    ret, frame = cap.read()
    # Neu ret = 0 frame -> thoat vong lap
    if not ret:
        break

# Xu ly anh
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray , (15, 15), 0)


    # Neu ret = 1 va frame >= 1 thi hien cua so hien khung hinh lay duoc
    cv2.imshow("Camera", frame)
    # Doi bam phim q de thoat vong lap
    if cv2.waitKey(1) == ord("q"):
        break

# Giai phong cap (capture) va dong cua so chuong tring -> thoat chuong trinh
cap.release()
cv2.destroyAllWindows()
