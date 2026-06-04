#Student Analyzer with Classes
"""Same project but now we organize everything using a class. 
This is the biggest concept jump so far so read slowly — do not rush this one."""

"""Right now our data and functions are separate. 
The students list lives in one place, and functions like add_student(), delete_student() live somewhere else. 
We keep passing students into every function manually.
A class lets us bundle data and functions together into one thing. 
Instead of a loose list and loose functions, we get one neat object that knows its own data and knows what to do with it.
Think of it like this — a class is a blueprint. Like a blueprint of a house.
 The blueprint defines what a house looks like. When you actually build a house from that blueprint,
   that house is called an object or an instance."""


import json
import os

FILENAME = "students.json"

class StudentAnalyzer:

    def __init__(self):
        self.students = self.load_students()

    def load_students(self):
        if os.path.exists(FILENAME):
            with open(FILENAME, "r") as file:
                return json.load(file)
        return []

    def save_students(self):
        with open(FILENAME, "w") as file:
            json.dump(self.students, file)

    def get_grade(self, score):
        if score >= 90:
            return "A"
        elif score >= 75:
            return "B"
        elif score >= 60:
            return "C"
        else:
            return "F"

    def get_score(self, name):
        while True:
            try:
                score = int(input(f"Enter score for {name}: "))
                if score < 0 or score > 100:
                    print("Score must be between 0 and 100. Try again.")
                else:
                    return score
            except ValueError:
                print("That is not a valid number. Try again.")

    def add_student(self):
        name = input("Enter student name: ")
        if name.strip() == "":
            print("Name cannot be empty.")
            return
        score = self.get_score(name)
        self.students.append({"name": name, "score": score})
        self.save_students()
        print(f"{name} added successfully!")

    def show_report(self):
        if len(self.students) == 0:
            print("No students added yet.")
            return
        print("\n======= GRADE REPORT =======")
        all_scores = []
        for student in self.students:
            name  = student["name"]
            score = student["score"]
            grade = self.get_grade(score)
            all_scores.append(score)
            print(f"{name:10} | Score: {score} | Grade: {grade}")
        print("============================")
        print(f"Average : {sum(all_scores) / len(all_scores):.1f}")
        print(f"Highest : {max(all_scores)}")
        print(f"Lowest  : {min(all_scores)}")

    def delete_student(self):
        if len(self.students) == 0:
            print("No students to delete.")
            return
        name = input("Enter name of student to delete: ")
        for student in self.students:
            if student["name"].lower() == name.lower():
                self.students.remove(student)
                self.save_students()
                print(f"{name} deleted successfully!")
                return
        print(f"Student '{name}' not found.")

    def run(self):
        while True:
            print("\n======= MENU =======")
            print("1. Add student")
            print("2. Show report")
            print("3. Delete student")
            print("4. Exit")
            print("====================")
            choice = input("Enter your choice (1-4): ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.show_report()
            elif choice == "3":
                self.delete_student()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1, 2, 3 or 4.")

app = StudentAnalyzer()
app.run()