################  STUDENT GRADE FILE MANAGER   #######
def calculate_grade(marks):
    if marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "F"
    
file = open("students.txt", "w")

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    grade = calculate_grade(marks)

    file.write(f"{name} {marks} {grade}\n")

file.close()

print("\nStudent Report")

file = open("students.txt", "r")

for line in file:
    print(line.strip())

file.close()