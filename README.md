# Python for Data Engineering

Tổng hợp bài thực hành xuyên suốt khóa học **Python for Data Engineers** (10 chủ đề từ nền tảng đến chuẩn production).

## Cấu trúc dự án

```text
python-de-project/
├── data/
│   ├── raw/            # Dữ liệu thô
│   └── cleaned/        # Dữ liệu sau khi làm sạch
├── src/                # Toàn bộ mã nguồn thực hành (#1 -> #10)
├── config.json         # Cấu hình đường dẫn pipeline
├── .env.example        # Mẫu biến môi trường (không chứa mật khẩu thật)
├── requirements.txt    # Danh sách thư viện Python
└── README.md
```

## Nội dung đã thực hành

1. **Python Foundations & Core Syntax** — Virtual environment, CLI, kiểu dữ liệu, cấu trúc dự án.
2. **Data Structures** — `list`, `tuple`, `set`, `dict` & làm phẳng JSON lồng nhau.
3. **File Handling** — Đọc/ghi `CSV`, `TXT`, `JSON` & xử lý đường dẫn động với `pathlib`.
4. **Functions, Modules & Packages** — Idempotency, tách `utils/`, `if __name__ == "__main__"`.
5. **Pandas** — DataFrame, xử lý `NaN`, ép kiểu, `groupby().agg()`, `cumsum()`.
6. **Error Handling, Logging & Debugging** — `try/except/finally`, `logging` levels, đọc Traceback, fail-fast.
7. **Databases & APIs** — Kết nối Snowflake bằng driver, REST APIs, Pagination, Retry logic.
8. **Object-Oriented Python (OOP)** — Đóng gói ETL `DataPipeline` & Config-driven pipeline (`config.json`).
9. **Performance, Concurrency & Scaling** — Vectorization vs Loop, Multithreading, Multiprocessing & GIL.
10. **Production-Grade Python** — Quản lý secrets an toàn bằng `.env`, `python-dotenv` & `.gitignore`.

## Hướng dẫn cài đặt & chạy

### 1. Tạo và kích hoạt môi trường ảo

- **Linux / macOS:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

- **Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .venv\Scripts\activate
  ```

### 2. Cài đặt thư viện

```bash
pip install -r requirements.txt
```

### 3. Cấu hình Snowflake & biến môi trường

> **Lưu ý cho phần Snowflake:** Để đăng ký tài khoản Snowflake Free Trial, tạo `DEMO_DB`, lấy `Account ID` và `LOGIN_NAME`, hãy xem phần **Databases & APIs** trong [video hướng dẫn của tác giả](https://www.youtube.com/watch?v=XMmfJFS_MFQ&t=25596s) để làm theo từng bước.


## Nguồn tham khảo

[![Python for Data Engineers Full Course 2026 | Data with Jay](https://img.youtube.com/vi/XMmfJFS_MFQ/maxresdefault.jpg)](https://www.youtube.com/watch?v=XMmfJFS_MFQ)

> **Python for Data Engineers Full Course 2026** (Data with Jay).