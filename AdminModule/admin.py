class Admin:
    def __init__(self, admin_name):
        self.admin_name = admin_name
    
    def delete_student(self, student):
        print(f"[Admin {self.admin_name}] đang xoá thông tin sinh viên {student.student_id}...")
        # Thao tác xoá
        print(f"Sinh viên có mã số {student.student_id} đã bị xoá.")
