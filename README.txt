1. THÔNG TIN CHUNG

- Môn học: Design & Implementation Practice
- Mục đích phần mềm: Quản lý thông tin sinh viên, thông tin khóa học và xử lý
  các giao dịch đăng ký học[cite: 90].
- Ngôn ngữ lập trình: Python
- Công cụ phát triển: Visual Studio Code

4. DANH SÁCH MODULE & CHỨC NĂNG

A. Student Module

- Vai trò: Quản lý toàn bộ thông tin hồ sơ cá nhân của sinh viên[cite: 103].
- Chức năng: Lưu trữ ID, Tên và hiển thị thông tin.

B. Course Module

- Vai trò: Quản lý thông tin chi tiết về các khóa học
- Chức năng: Lưu trữ ID khóa học, Tên khóa học.

C. Enrollment Module (Module Trung Tâm)

- Vai trò: Xử lý giao dịch đăng ký học, liên kết giữa Sinh viên và Khóa học
- Phụ thuộc: Cần dữ liệu từ Student Module và Course Module để xác thực

D. Admin Module

- Vai trò: Quản trị hệ thống và can thiệp dữ liệu
- Phụ thuộc: Có quyền thao tác xóa/sửa trên các module khác

4. CẤU TRÚC THƯ MỤC PROJECT

StudentManagementSystem/
│
├── main.py # File thực thi chính (Entry Point)
├── README.txt # Tài liệu hướng dẫn
├── Student/ # Package chứa Student Module
├── Course/ # Package chứa Course Module
├── Enrollment/ # Package chứa Enrollment Module
└── Admin/ # Package chứa Admin Module

5. HƯỚNG DẪN CÀI ĐẶT & CHẠY THỬ

Bước 1: Cài đặt môi trường

- Cần cài đặt Python (phiên bản 3.x trở lên).

Bước 2: Mở Project

- Mở thư mục 'StudentManagementSystem' bằng Visual Studio Code.

Bước 3: Chạy chương trình

- Mở Terminal trong VS Code (Ctrl + `).
- Nhập lệnh sau để chạy:
  python main.py

Bước 4: Kiểm tra kết quả

- Chương trình sẽ hiển thị thông tin sinh viên, khóa học mẫu.
- Hiển thị thông báo đăng ký khóa học thành công.
- Hiển thị log mô phỏng thao tác xóa sinh viên của Admin.
