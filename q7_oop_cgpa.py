"""
DTS 216 - Python for Data Science
Question 7: Object-Oriented Programming
"""


class Student:
    """Represents a university student with CGPA-based classification."""

    def __init__(self, name, matric_number, department, level, cgpa):
        self.name = name
        self.matric_number = matric_number
        self.department = department
        self.level = level
        self.cgpa = cgpa

    def display_information(self):
        """Prints the student's bio-data."""
        print(f"Name: {self.name}")
        print(f"Matric Number: {self.matric_number}")
        print(f"Department: {self.department}")
        print(f"Level: {self.level}")
        print(f"CGPA: {self.cgpa}")

    def calculate_class(self):
        """Returns the degree classification based on CGPA."""
        if 4.50 <= self.cgpa <= 5.00:
            return "First Class"
        elif 3.50 <= self.cgpa <= 4.49:
            return "Second Class Upper"
        elif 2.40 <= self.cgpa <= 3.49:
            return "Second Class Lower"
        elif 1.50 <= self.cgpa <= 2.39:
            return "Third Class"
        else:
            return "Pass"


print("=" * 50)
print("7. STUDENT CLASS WITH CGPA CLASSIFICATION")
print("=" * 50)

# Create five student objects
students = [
    Student("Catherine Adeyemi", "DSC/23/045", "Data Science and Analytics", "200", 4.72),
    Student("Ibrahim Musa", "CSC/22/018", "Computer Science", "300", 3.85),
    Student("Ada Eze", "STA/21/033", "Statistics", "400", 2.95),
    Student("Sam Bello", "PHY/23/009", "Physics", "200", 1.80),
    Student("Mary Jane", "ECO/22/067", "Economics", "300", 1.20),
]

for student in students:
    student.display_information()
    print(f"Class of Degree: {student.calculate_class()}")
    print("-" * 40)
