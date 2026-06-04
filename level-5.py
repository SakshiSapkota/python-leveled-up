"""Same project but now instead of just adding students and 
printing a report, the user gets a menu to choose what they want to do. 
This is how real programs work — you give the user options and the program responds accordingly."""

import json
import os

FILENAME = "students.json"

def load_students():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            return json.load(file)
    return []

def save_students(students):
    with open(FILENAME, "w") as file:
        json.dump(students, file)

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    
def get_score(name):
    while True:
        try:
            score = int(input("enter score for " + name + ": "  ))
            if 0 <= score <= 100:
                return score
            else:
                print("please enter a score between 0 and 100.")
        except ValueError:
            print("invalid input. please enter a valid integer.")

def add_student(students):
    name = input("enter student name: ")
    if name.strip() == "":
        print("name cannot be empty.")
        return
    score = get_score(name)
    students.append({"name": name, "score": score})
    save_students(students)
    print("student added successfully.")

all_scores = []

def show_report(student  s):
    if not students:
        print("no students to show.")
        return
    print("\nstudent report:")
    for student in students:
        name = student['name']
        score = student['score']
        grade = get_grade(score)
        all_scores.append(score)
        print(f"{name:10} | Score: {score} | Grade: {grade}")
    print("============================")
    print(f"Average : {sum(all_scores) / len(all_scores):.1f}")
    print(f"Highest : {max(all_scores)}")
    print(f"Lowest  : {min(all_scores)}")

def delete_student(students):
    if len(students) == 0:
        print("no students to delete.")
        return
    name = input("enter student name to delete: ")
    for student in students:
        if student['name'].lower() == name.lower():
            students.remove(student)
            save_students(students)
            print("student deleted successfully.")
            return
    print("student not found.")

def menu():
    print("\n======= MENU =======")
    print("1. Add student")
    print("2. Show report")
    print("3. Delete student")
    print("4. Exit")
    print("====================")

students = load_students()

while True:
    menu()
    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_student(students)
    elif choice == "2":
        show_report(students)
    elif choice == "3":
        delete_student(students)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3 or 4.")