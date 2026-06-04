#student grade analyzer with user input
"""Same idea as before, but now the user adds 
students themselves instead of data being hardcoded. 
Program keeps asking for students until you say done, then prints the full report."""

students=[]
print("=========add students=========")

while True:
    name=input("Enter student name (or 'done' to finish): ")
    if name.lower() == 'done':
        break
    score=int(input("Enter student score: "))
    students.append({"name": name, "score": score})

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
    
print("\n=========student grades=========")

all_scores = []
for student in students:
    name = student["name"]
    score = student["score"]
    grade = get_score(score)
    all_scores.append(score)
    print(f"{name:10} | Score: {score:3} | Grade: {grade}")

print("\n===========================================")
print(f"average score: {sum(all_scores)/len(all_scores):.1f}")
print(f"highest score: {max(all_scores)}")
print(f"lowest score: {min(all_scores)}")
