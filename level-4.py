#Student Analyzer with Error Handling
"""Same project, but now we make it bulletproof. 
Right now if the user types "abc" instead of a number for the score, 
the program crashes. We fix that with error handling."""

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
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "F"

def get_score(name):
    while True:
        try:
            score = int(input(f"Enter score for {name}: "))
            if score < 0 or score > 100:
                print("Score must be between 0 and 100. Try again.")
            else:
                return score
        except ValueError:
            print("That is not a valid number. Try again.")

students = load_students()

print("=== Add Students ===")

while True:
    name = input("Enter student name (or 'done' to finish): ")
    if name.lower() == "done":
        break
    if name.strip() == "":
        print("Name cannot be empty. Try again.")
        continue
    score = get_score(name)
    students.append({"name": name, "score": score})

save_students(students)

print("\n======= GRADE REPORT =======")

all_scores = []

for student in students:
    name  = student["name"]
    score = student["score"]
    grade = get_grade(score)
    all_scores.append(score)
    print(f"{name:10} | Score: {score} | Grade: {grade}")

print("============================")
print(f"Average : {sum(all_scores) / len(all_scores):.1f}")
print(f"Highest : {max(all_scores)}")
print(f"Lowest  : {min(all_scores)}")