###grade management system with file storage

class Student:

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def calculate_percentage(self):
        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 50:
            return "D"
        else:
            return "F"

    def save_to_file(self):
        percentage = self.calculate_percentage()
        grade = self.calculate_grade()

        with open("students.txt", "a") as file:
            file.write(
                f"{self.roll_no},{self.name},{percentage:.2f},{grade}\n"
            )

    def display(self):
        print("\nStudent Details")
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Percentage:", round(self.calculate_percentage(), 2))
        print("Grade:", self.calculate_grade())


while True:

    print("\n===== GRADE MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Records")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        roll_no = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")

        marks = []

        for i in range(5):
            mark = float(input(f"Enter Subject {i+1} Marks: "))
            marks.append(mark)

        student = Student(roll_no, name, marks)

        student.save_to_file()

        print("Record Saved Successfully!")

    elif choice == "2":

        try:
            with open("students.txt", "r") as file:
                print("\n------ STUDENT RECORDS ------")

                for record in file:
                    print(record.strip())

        except FileNotFoundError:
            print("No records found.")

    elif choice == "3":
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")