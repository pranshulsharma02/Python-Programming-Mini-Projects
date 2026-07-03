###   student grade file manager using file handling

class Student:

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        avg = self.marks

        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "F"


class GradeManager:

    def __init__(self, filename="students.txt"):
        self.filename = filename

    def add_student(self):
        roll_no = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        marks = float(input("Enter Marks: "))

        student = Student(roll_no, name, marks)
        grade = student.calculate_grade()

        with open(self.filename, "a") as file:
            file.write(f"{roll_no},{name},{marks},{grade}\n")

        print("Student Record Added Successfully!")

    def view_students(self):
        try:
            with open(self.filename, "r") as file:
                records = file.readlines()

                if not records:
                    print("No records found.")
                    return

                print("\n----- STUDENT RECORDS -----")
                for record in records:
                    print(record.strip())

        except FileNotFoundError:
            print("Student file not found.")

    def search_student(self):
        roll = input("Enter Roll Number to Search: ")

        try:
            found = False

            with open(self.filename, "r") as file:
                for record in file:
                    data = record.strip().split(",")

                    if data[0] == roll:
                        print("\nStudent Found:")
                        print("Roll No :", data[0])
                        print("Name    :", data[1])
                        print("Marks   :", data[2])
                        print("Grade   :", data[3])
                        found = True

            if not found:
                print("Student not found.")

        except FileNotFoundError:
            print("Student file not found.")


manager = GradeManager()

while True:

    print("\n===== STUDENT GRADE FILE MANAGER =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        manager.add_student()

    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        manager.search_student()

    elif choice == "4":
        print("Program Closed.")
        break

    else:
        print("Invalid Choice!")