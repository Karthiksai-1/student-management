"""Main entry point for the Student Management Application."""

from student import StudentManager
from course import CourseManager


def main() -> None:
    student_manager = StudentManager()
    course_manager = CourseManager()

    # Add sample students
    student_manager.add_student("S101", "Nirudi Sai Karthikeya", "nirudisaikarthikeya@gmail.com")
    student_manager.add_student("S102", "Aarav Sharma", "aarav.sharma@example.com")

    # Add sample courses
    course_manager.add_course("CS101", "Version Control with Git & GitHub", 3)
    course_manager.add_course("CS102", "Python Programming", 4)

    print("=== Student Management Application ===")
    print("\nEnrolled Students:")
    for student in student_manager.list_students():
        print(f"  - {student}")

    print("\nAvailable Courses:")
    for course in course_manager.list_courses():
        print(f"  - {course}")


if __name__ == "__main__":
    main()
