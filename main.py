from StudentModule.student import Student
from CourseModule.course import Course
from EnrollmentModule.enrollment import Enrollment
from AdminModule.admin import Admin

def main():
    print("=== HỆ THỐNG QUẢN LÝ SINH VIÊN ===")

    s1 = Student("SV001", "Nguyễn Văn A")
    s2 = Student("SV002", "Trần Thị B")

    c1 = Course("CS 403", "Công nghệ phần mềm")
    c2 = Course("CR 250", "Hệ thống máy tính")

    s1.show_info()
    c1.show_course_info()

    print("\n---------------------------")

    enrollment_system = Enrollment()

    enrollment_system.register_student_to_course(s1, c1)
    enrollment_system.register_student_to_course(s2, c2)
    enrollment_system.register_student_to_course(s1, c2)
    enrollment_system.register_student_to_course(s2, c2)

    enrollment_system.show_all_enrollments()

    print("\n---------------------------")

    admin = Admin("RootUser")
    admin.delete_student(s2)

if __name__ == "__main__":
    main()