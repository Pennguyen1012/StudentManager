class Course:
    def __init__(self, course_id, course_name):
        self.course_id = course_id
        self.course_name = course_name
    
    def show_course_info(self):
        print(f"[Thông tin môn học] Mã môn: {self.course_id} | Tên môn: {self.course_name}")
