""" a student grade analyzer that calculates the average, highest, and lowest scores, and assigns letter grades based on the scores.
You have a list of students with their scores. The program will:

Store student data
Calculate average, highest, lowest score
Assign grades to each student
Print a full report"""

students=[{"name":"sakshi","score":80},{"name":"goma","score":80},{"name":"saksham","score":67},{"name":"shyam","score":54}]

def get_grade(scxore):
    if score>=90:
        return "A"
    elif score>=75:
        return "B"
    elif score>=60:
        return "C"
    else:
        return "F"
    
print("================Student Grade Report================")
all_scores=[]
    
for student in students:
    name=student["name"]
    score=student["score"]
    grade=get_grade(score)
    all_scores.append(score)
    print(f"{name:10} | score:{score:3} | grade:{grade}")

print("================================================")
print(f"Average Score: {sum(all_scores)/len(all_scores):.2f}")
print(f"Highest Score: {max(all_scores)}")
print(f"Lowest Score: {min(all_scores)}")