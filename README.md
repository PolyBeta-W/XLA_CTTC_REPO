# YÊU CẦU
- Python (Tick Add Python to Path trong lúc cài đặt).
- VSCode có 2 extension: PlatformIO + Python.

# Setup để chạy chương trình
- Mở thư mục `XLA_CTTC` bằng VSCode.
- Mở Terminal tại thư mục tại dự án (Dùng Ctrl + J và chú ý đường dẫn) và chạy lần lượt các lệnh sau:

- `python -m venv venv`
- `.\venv\Scripts\activate`
- `pip install --upgrade pip`
- `pip install -r requirements.txt`

Sau đó: Ctrl + Shift + P -> Python: Select Interpreter -> chọn `.\venv\Scripts\python.exe`


Chạy thử: python vision/main.py

Build phần nhúng: Qua firmware>src>main.c và Build như bình thường.
