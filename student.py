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

    def clear_all_students(self) -> None:
        """Experimental method that will be reverted."""
        self.students.clear()
