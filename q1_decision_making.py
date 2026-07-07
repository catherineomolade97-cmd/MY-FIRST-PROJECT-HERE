"""
DTS 216 - Python for Data Science
Question 1: Decision Making
"""

# ---------------------------------------------------------
# 1a. Grade classifier for five courses
# ---------------------------------------------------------

def classify_grade(average):
    """Return a letter grade for a given average score."""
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


def grade_five_courses(scores):
    """
    Accepts a list of 5 course scores, prints each score,
    the average, and the resulting grade.
    """
    if len(scores) != 5:
        raise ValueError("Exactly 5 scores are required.")

    print("Individual scores:")
    for i, score in enumerate(scores, start=1):
        print(f"  Course {i}: {score}")

    average = sum(scores) / len(scores)
    grade = classify_grade(average)

    print(f"Average score: {average:.2f}")
    print(f"Grade: {grade}")
    return average, grade


print("=" * 50)
print("1a. GRADE CLASSIFIER")
print("=" * 50)
sample_scores = [78, 65, 55, 42, 90]
grade_five_courses(sample_scores)

# ---------------------------------------------------------
# 1b. Lists, tuples, dictionaries, and sets
# ---------------------------------------------------------
print("\n" + "=" * 50)
print("1b. LISTS, TUPLES, DICTIONARIES, SETS")
print("=" * 50)

# List: ordered, mutable collection - good for a changing list of course names
courses_list = ["Python", "Statistics", "Calculus", "Data Structures", "HCI"]
courses_list.append("Databases")  # lists can be modified
print("List (courses):", courses_list)

# Tuple: ordered, immutable collection - good for fixed data like coordinates
student_tuple = ("Catherine", "DSC/2023/045", "200 Level")
print("Tuple (student record):", student_tuple)

# Dictionary: key-value pairs - good for looking up a score by course name
scores_dict = {
    "Python": 78,
    "Statistics": 65,
    "Calculus": 55,
    "Data Structures": 42,
    "HCI": 90,
}
print("Dictionary (course: score):", scores_dict)
print("Score in Python course:", scores_dict["Python"])

# Set: unordered collection of unique items - good for removing duplicates
grades_set = {"A", "B", "C", "B", "A", "F"}
print("Set (unique grades achieved):", grades_set)

# ---------------------------------------------------------
# 1c. Type conversion
# ---------------------------------------------------------
print("\n" + "=" * 50)
print("1c. TYPE CONVERSION")
print("=" * 50)

score_str = "85"
score_int = int(score_str)          # string -> int
score_float = float(score_int)      # int -> float
score_back_to_str = str(score_float)  # float -> string

print(f"Original (string): {score_str!r}  type: {type(score_str)}")
print(f"Converted to int: {score_int!r}  type: {type(score_int)}")
print(f"Converted to float: {score_float!r}  type: {type(score_float)}")
print(f"Converted back to string: {score_back_to_str!r}  type: {type(score_back_to_str)}")

# ---------------------------------------------------------
# 1d. Loops and loop control - prime numbers between 1 and 100
# ---------------------------------------------------------
print("\n" + "=" * 50)
print("1d. PRIME NUMBERS BETWEEN 1 AND 100")
print("=" * 50)

primes = []
for num in range(2, 101):          # 1 is not prime, so start at 2
    is_prime = True
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            is_prime = False
            break                  # loop control: stop checking once a divisor is found
    if is_prime:
        primes.append(num)

print("Prime numbers between 1 and 100:")
print(primes)
print(f"Total primes found: {len(primes)}")
