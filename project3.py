######### studen analysis result
students = {}        # Dictionary to store student name and marks
seen_marks = set()   # Set to track marks already entered
duplicate_marks = set()  # Set to store duplicate marks

n = int(input("Enter number of students: "))

for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    marks = int(input(f"Enter marks of {name}: "))


    students[name] = marks


    if marks in seen_marks:
        duplicate_marks.add(marks)
    else:
        seen_marks.add(marks)
   
print("--- Student Results ---")
for name, marks in students.items():
    print(f"{name}: {marks}")

print("--- Duplicate Marks ---")
if duplicate_marks:
    for mark in duplicate_marks:
        print(f"Duplicate mark found: {mark}")
else:
    print("No duplicate marks found.")