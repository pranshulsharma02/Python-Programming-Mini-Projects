####  4.Student Marks Analyzer with Pandas — 
# Reads marks from CSV, filters pass/fail, 
# sorts by score, adds a grade column using apply(), 
# exports cleaned data to a new CSV.
import pandas as pd

class StudentMarksAnalyzer:

    def __init__(self, filename):
        self.filename = filename
        self.df = pd.read_csv(filename)

    def add_grade(self):

        def grade(marks):
            if marks >= 90:
                return "A+"
            elif marks >= 80:
                return "A"
            elif marks >= 70:
                return "B"
            elif marks >= 60:
                return "C"
            elif marks >= 50:
                return "D"
            else:
                return "F"

        self.df["Grade"] = self.df["Marks"].apply(grade)

    def pass_fail_analysis(self):

        self.df["Status"] = self.df["Marks"].apply(
            lambda x: "Pass" if x >= 40 else "Fail"
        )

    def sort_students(self):

        self.df = self.df.sort_values(
            by="Marks",
            ascending=False
        )

    def display_report(self):

        print("\n===== STUDENT REPORT =====")
        print(self.df)

    def save_report(self):

        self.df.to_csv(
            "students_report.csv",
            index=False
        )

        print("\nReport saved as students_report.csv")


analyzer = StudentMarksAnalyzer("students.csv")

analyzer.add_grade()

analyzer.pass_fail_analysis()

analyzer.sort_students()

analyzer.display_report()

analyzer.save_report()