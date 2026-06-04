#save and load student data from file 
"""Same student analyzer, 
4but now the data saves to a real file on your computer. 
Next time you run the program, it loads the old students back instead of starting empty."""

import json 
import os 

FILENAME="students_data.json"
def load_satudents():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, 'r') as file:
        return json.load(file)
    
def save_students(students):
    with open(FILENAME, 'w') as file:
        json.dump(students, file, indent=4)

def get_score(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

students = load_satudents()

while True:
    name = input("Enter student name (or 'exit' to quit): ")
    if name.lower() == 'exit':
        break
    score = float(input("Enter student score: "))
    grade = get_score(score)
    students.append({'name': name, 'score': score, 'grade': grade})
    
save_students(students)
print("Student data saved successfully!")

all_scores=[]
print("-------------------------------------------------------")
for student in students:
    name = student['name']
    score = student['score']        
    grade = get_score(score)
    all_scores.append(score)
    print(f"Student: {name:10} | Score: {score}  | Grade: {grade}")

print("=================================================")
print(f"Average Score: {sum(all_scores)/len(all_scores):.1f}")
print(f"Highest Score: {max(all_scores)}")
print(f"Lowest Score: {min(all_scores)}")