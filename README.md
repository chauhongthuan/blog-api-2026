# Project: Blog API - Group 5

Dự án xây dựng hệ thống API cho nền tảng Blog cá nhân, sử dụng framework FastAPI và cơ sở dữ liệu SQLite. Đây là sản phẩm hoàn thiện phục vụ cho việc quản lý bài viết và tương tác qua giao thức HTTP.

---

## 🛠 Công nghệ sử dụng

* **Ngôn ngữ:** Python 3.9+
* **Framework:** FastAPI
* **Database:** SQLite (SQLAlchemy ORM)
* **Validation:** Pydantic
* **Environment:** Python-dotenv

---

## 📂 Cấu trúc dự án

* `main.py`: Điểm khởi đầu của ứng dụng, chứa các route API chính.
* `database.py`: Cấu hình kết nối cơ sở dữ liệu và định nghĩa các Model (Bảng dữ liệu).
* `.env`: Quản lý các biến môi trường và cấu hình hệ thống.
* `requirements.txt`: Danh sách các thư viện cần thiết để khởi chạy dự án.
* `blog.db`: Cơ sở dữ liệu SQLite được khởi tạo tự động.
* `Postman_collection.json`: Bộ công cụ dùng để kiểm thử các Endpoint.

---

## 🚀 Hướng dẫn cài đặt và khởi chạy

### 1. Cài đặt môi trường

Đảm bảo bạn đã cài đặt Python, sau đó chạy lệnh để cài đặt các thư viện bổ trợ:

```bash
pip install -r requirements.txt

```

### 2. Khởi chạy Server

Sử dụng Uvicorn để chạy ứng dụng ở chế độ phát triển:

```bash
uvicorn main:app --reload

```

Hệ thống sẽ mặc định chạy tại: `http://127.0.0.1:8000`

### 3. Kiểm tra tài liệu API (Swagger UI)

FastAPI tự động tạo tài liệu tương tác giúp việc test API trở nên dễ dàng hơn:

* **Swagger UI:** `http://127.0.0.1:8000/docs`
* **Redoc:** `http://127.0.0.1:8000/redoc`

---

## 📝 Danh sách API Endpoints

| Phương thức | Endpoint | Chức năng |
| --- | --- | --- |
| `GET` | `/` | Kiểm tra trạng thái hệ thống |
| `GET` | `/posts/` | Lấy danh sách toàn bộ bài viết |
| `POST` | `/posts/` | Tạo bài viết mới |
| `GET` | `/posts/{id}` | Lấy chi tiết bài viết theo ID |
| `PUT` | `/posts/{id}` | Cập nhật nội dung bài viết |
| `DELETE` | `/posts/{id}` | Xóa bài viết khỏi hệ thống |

---

## 👥 Thành viên thực hiện

**Nhóm: Group 5**