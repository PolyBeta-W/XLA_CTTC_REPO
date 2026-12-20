<div align="center">

# XỬ LÝ ẢNH - THẦY TUYỀN

| **TÊN** | **LỚP** |
| :---: | :---: |
| PHAN TUẤN ANH | CĐ TĐ 25B |
| CÁC THÀNH VIÊN KHÁC | LỚP KHÁC |

</div>

## YÊU CẦU

- Python (Tick **Add Python to Path** trong lúc cài đặt).
- VSCode có 2 extension: **PlatformIO + Python**.

## SETUP ĐỂ CHẠY CHƯƠNG TRÌNH

- Mở thư mục **`XLA_CTTC`** bằng VSCode.
- Mở Terminal tại thư mục tại dự án (Dùng Ctrl + J và chú ý đường dẫn) và chạy lần lượt các lệnh sau:

```bash
python -m venv venv
.\venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

- Nếu đang xài Linux/MacOS thì **`.\venv\Scripts\activate`** thay bằng

```bash
source venv/bin/activate
```

Sau đó: **`Ctrl + Shift + P`** -> **`Python: Select Interpreter`** -> chọn **`.\venv\Scripts\python.exe`**

- Chạy thử:

```bash
python vision/main.py
```

- Build phần nhúng: Qua `firmware>src>main.c` và Build như bình thường.

<br> <br> <br>

## CÁC HẠNG MỤC ĐÃ HOÀN THÀNH

- [ ] MÁY TÍNH NHÚNG
- [ ] VI ĐIỀU KHIỂN
