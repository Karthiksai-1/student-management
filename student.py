"""Student module for the Student Management Application."""


class Student:
    """Represents a student record."""

    def __init__(self, student_id: str, name: str, email: str):
        self.student_id = student_id
        self.name = name
        self.email = email

    def __str__(self) -> str:
        return f"[{self.student_id}] {self.name} ({self.email})"


class StudentManager:
    """Manages a collection of students."""

    def __init__(self):
        self.students: list[Student] = []

    def add_student(self, student_id: str, name: str, email: str) -> Student:
        student = Student(student_id, name, email)
        self.students.append(student)
        return student

    def list_students(self) -> list[Student]:
        return list(self.students)

    def find_student_by_id(self, student_id: str) -> Student | None:
        """Search and return a student matching the given ID."""
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def update_student_email(self, student_id: str, new_email: str) -> bool:
        """Update a student's email address by ID."""
        student = self.find_student_by_id(student_id)
        if student is None:
            return False
        student.email = new_email
        return True
