# Task 4 - Data Structures Deep Dive

# Sample dataset (Nested List + Dictionary)
students = [
    {"name": "Sasi", "marks": [80, 90, 85]},
    {"name": "Ravi", "marks": [70, 60, 65]},
    {"name": "Anu", "marks": [90, 95, 92]},
    {"name": "Sasi", "marks": [80, 90, 85]}  # duplicate
]

# 1. Remove duplicates safely using set
seen = set()
cleaned_students = []

for s in students:
    key = (s["name"], tuple(s["marks"]))  # convert list → tuple (hashable)
    if key not in seen:
        seen.add(key)
        cleaned_students.append(s)

print("Cleaned Data:", cleaned_students)

# 2. Calculate average marks
for student in cleaned_students:
    student["average"] = round(sum(student["marks"]) / len(student["marks"]), 2)

# 3. Dictionary comprehension (name → average)
student_avg = {s["name"]: s["average"] for s in cleaned_students}
print("Average Dictionary:", student_avg)

# 4. Filter top students (average > 80)
top_students = [s for s in cleaned_students if s["average"] > 80]
print("Top Students:", top_students)

# 5. Convert names into tuple (immutable)
student_names = tuple(s["name"] for s in cleaned_students)
print("Student Names (Tuple):", student_names)