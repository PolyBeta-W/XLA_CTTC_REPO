Yêu cầu:
    - VS CODE + PLATFORMIO + PYTHON EXTENSIONS
    - Add Python to Path
    - Trỏ Python Interpreter đến .\venv\Scripts\python.exe

Tại thư mục XLA_CTTC mở Terminal, nhập lần lượt các lệnh sau:

python -m venv venv
.\venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt


Chạy thử: python vision/main.py
