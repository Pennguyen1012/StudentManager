class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
    
    # Tra cứu thông tin của sinh viên
    def show_info(self):
        print(f"[Thông tin sinh viên] MSSV: {self.student_id} | Tên: {self.name}")

    def update_name(self, new_name):
        self.name = new_name
        print(f"Đã đổi tên của sinh viên có MSSV {self.student_id} thành {self.name}")
