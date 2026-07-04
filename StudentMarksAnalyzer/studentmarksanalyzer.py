from functools import reduce

# Student data
students = [
    {"name": "Sai", "marks": [95, 92, 90]},
    {"name": "Rahul", "marks": [70, 80, 75]},
    {"name": "Anjali", "marks": [99, 97, 98]},
    {"name": "Kiran", "marks": [85, 88, 84]},
    {"name": "Priya", "marks": [91, 94, 93]}
]
#Adding average marks to each student
students = list(
    map(
        lambda s: {
            **s,
            "avg": sum(s["marks"]) / len(s["marks"])
        },
        students
    )
)

# Calculate total marks
total_marks = reduce(
    lambda total, student: total + sum(student["marks"]),
    students,
    0
)

# Filter toppers
toppers = list(
    filter(
        lambda s: s["avg"] > 90,
        students
    )
)

# Sorted by name
sorted_students = sorted(
    students,
    key=lambda s: s["name"]
)


print("=" * 50)
print("ALL STUDENTS")
print("=" * 50)

for student in students:
    print(student)

print("\nTotal Marks of Class:", total_marks)

print("\nTopper Students")

for student in toppers:
    print(student["name"], "-", round(student["avg"], 2))

print("\nStudents Sorted by Name")

for student in sorted_students:
    print(student["name"], "-", round(student["avg"], 2))