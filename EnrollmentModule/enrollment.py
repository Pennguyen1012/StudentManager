class Enrollment:
    def __init__(self):
        self.enrollment_list = []

    def register_student_to_course(self, student, course):
        # Kiểm tra thông tin có tồn tại
        if student and course:
            record = {
                "student_id": student.student_id,
                "student_name": student.name,
                "course_name": course.course_name
            }
            self.enrollment_list.append(record)
            print(f"Đã thêm sinh viên {student.name} có mã số sinh viên {student.student_id} đã đăng kí vào lớp {course.course_name} thành công")
        else:
            print("ERROR: Thông tin sinh viên hoặc môn học không hợp lệ")

    def show_all_enrollments(self):
        print("\n--- Danh sách đăng kí môn học ---")
        for record in self.enrollment_list:
            print(f"Tên sinh viên: {record['student_name']} | MSSV: {record['student_id']} | Môn học: {record['course_name']}")