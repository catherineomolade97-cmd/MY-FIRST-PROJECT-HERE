"""
DTS 216 - Python for Data Science
Question 2: File Handling & OOP
"""

# ---------------------------------------------------------
# File handling: word count with exception handling
# ---------------------------------------------------------

def count_words_in_file(input_path, output_path):
    """
    Reads a text file, counts the number of words, and writes
    the result to another file. Handles the case where the
    input file does not exist.
    """
    try:
        with open(input_path, "r") as infile:
            content = infile.read()
        word_count = len(content.split())

        with open(output_path, "w") as outfile:
            outfile.write(f"The file '{input_path}' contains {word_count} words.\n")

        print(f"Success: {word_count} words counted and written to '{output_path}'.")
        return word_count

    except FileNotFoundError:
        print(f"Error: The file '{input_path}' does not exist.")
        return None


print("=" * 50)
print("FILE HANDLING")
print("=" * 50)

# Create a sample input file first so the demo has something to read
with open("sample_input.txt", "w") as f:
    f.write("Data science combines statistics programming and domain knowledge "
            "to extract insight from data. Python is a popular tool for this work.")

count_words_in_file("sample_input.txt", "word_count_result.txt")

# Demonstrate exception handling on a file that does not exist
count_words_in_file("this_file_does_not_exist.txt", "word_count_result.txt")

with open("word_count_result.txt") as f:
    print("Contents of result file:", f.read().strip())

# ---------------------------------------------------------
# OOP: Student class and GraduateStudent subclass
# ---------------------------------------------------------
print("\n" + "=" * 50)
print("OOP: STUDENT CLASS AND INHERITANCE")
print("=" * 50)


class Student:
    """Represents a basic student record."""

    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks  # list of scores

    def calculate_grade(self):
        """Calculates grade from the average of the student's marks."""
        average = sum(self.marks) / len(self.marks)
        if average >= 70:
            return "A"
        elif average >= 60:
            return "B"
        elif average >= 50:
            return "C"
        elif average >= 45:
            return "D"
        elif average >= 40:
            return "E"
        else:
            return "F"

    def __str__(self):
        return f"Student({self.name}, Roll: {self.roll_number}, Grade: {self.calculate_grade()})"


class GraduateStudent(Student):
    """
    Extends Student with a research topic attribute, demonstrating
    inheritance (GraduateStudent IS-A Student, plus extra attributes).
    """

    def __init__(self, name, roll_number, marks, research_topic):
        super().__init__(name, roll_number, marks)  # reuse the parent constructor
        self.research_topic = research_topic

    def __str__(self):
        base = super().__str__()
        return f"{base}, Research Topic: {self.research_topic}"


# Demonstrate the base class
s1 = Student("Ibrahim Musa", "DSC/001", [80, 75, 68])
print(s1)

# Demonstrate the subclass
g1 = GraduateStudent("Catherine Adeyemi", "DSC/045", [88, 92, 79], "Predictive Analytics in Healthcare")
print(g1)

# Show that GraduateStudent still has access to inherited methods
print("Graduate student's grade (inherited method):", g1.calculate_grade())
