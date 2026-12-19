from pathlib import Path
import cv2

# Đường dẫn gốc dự án (XLA_CTTC)
BASE_DIR = Path(__file__).resolve().parent.parent
OUT_PATH = BASE_DIR / "data" / "output" / "webcam_test.png"

# Kiểm tra phiên bản và module mở rộng (contrib)
print("OpenCV version:", cv2.__version__)
print("Co module aruco (contrib):", hasattr(cv2, "aruco"))

# Mở webcam mặc định (đổi 0 -> 1 nếu có nhiều camera)
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Khong mo duoc webcam!")

print("Dang chay webcam... Nhan 's' de chup & luu anh, nhan 'q' de thoat.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Khong doc duoc khung hinh tu webcam.")
        break

    # Vẽ khung và thông tin lên video
    h, w = frame.shape[:2]
    cv2.rectangle(frame, (20, 20), (w - 20, h - 20), (0, 255, 120), 2)
    cv2.putText(
        frame,
        f"XLA_CTTC - OpenCV v{cv2.__version__}",
        (35, 55),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 120),
        2,
    )
    cv2.putText(
        frame,
        "S: Chup anh  |  Q: Thoat",
        (35, h - 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2,
    )

    cv2.imshow("XLA_CTTC - Webcam Test", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("s"):
        OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(OUT_PATH), frame)
        print(f"Da luu anh tai: {OUT_PATH}")
    elif key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
