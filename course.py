"""Course module for the Student Management Application."""


class Course:
    """Represents an academic course."""

    def __init__(self, course_code: str, title: str, credits: int):
        self.course_code = course_code
        self.title = title
        self.credits = credits

    def __str__(self) -> str:
        return f"{self.course_code}: {self.title} ({self.credits} credits)"


class CourseManager:
    """Manages available courses."""

    def __init__(self):
        self.courses: list[Course] = []

    def add_course(self, course_code: str, title: str, credits: int) -> Course:
        course = Course(course_code, title, credits)
        self.courses.append(course)
        return course

    def list_courses(self) -> list[Course]:
        return list(self.courses)
