"""Course module for the Student Management Application."""


class Course:
    """Represents an academic course with enrollment tracking."""

    def __init__(self, course_code: str, title: str, credits: int, instructor: str = "TBD"):
        self.course_code = course_code
        self.title = title
        self.credits = credits
        self.instructor = instructor
        self.enrolled_student_ids: list[str] = []

    def enroll_student(self, student_id: str) -> bool:
        """Enroll a student by ID if not already enrolled."""
        if student_id in self.enrolled_student_ids:
            return False
        self.enrolled_student_ids.append(student_id)
        return True

    def __str__(self) -> str:
        enrolled_count = len(self.enrolled_student_ids)
        return (
            f"{self.course_code}: {self.title} "
            f"({self.credits} credits | Instructor: {self.instructor} | Enrolled: {enrolled_count})"
        )


class CourseManager:
    """Manages available courses and course enrollments."""

    def __init__(self):
        self.courses: list[Course] = []

    def add_course(
        self, course_code: str, title: str, credits: int, instructor: str = "TBD"
    ) -> Course:
        course = Course(course_code, title, credits, instructor)
        self.courses.append(course)
        return course

    def list_courses(self) -> list[Course]:
        return list(self.courses)

    def find_course_by_code(self, course_code: str) -> Course | None:
        """Search and return a course matching the given course code."""
        for course in self.courses:
            if course.course_code.upper() == course_code.upper():
                return course
        return None

    def update_course_credits(self, course_code: str, new_credits: int) -> bool:
        """Update the credit value for an existing course."""
        if new_credits <= 0:
            raise ValueError("Credits must be a positive integer.")
        course = self.find_course_by_code(course_code)
        if course is None:
            return False
        course.credits = new_credits
        return True

    def enroll_student_in_course(self, course_code: str, student_id: str) -> bool:
        """Enroll a student in a course identified by course_code."""
        course = self.find_course_by_code(course_code)
        if course is None:
            return False
        return course.enroll_student(student_id)

    def remove_course(self, course_code: str) -> bool:
        """Remove a course by its course code."""
        course = self.find_course_by_code(course_code)
        if course is None:
            return False
        self.courses.remove(course)
        return True
