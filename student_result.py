print("Student computational result")
first_ca = int(input("First C. A score "))
second_ca = int(input("Second C. A score "))
exams = int(input("Examination score "))
total_score = first_ca + second_ca + exams
print(total_score)
#grade
if total_score < 40:
    print("F")
elif total_score < 50:
    print("D")
elif total_score < 60:
    print("c")
elif total_score < 70:
    print("B")
else:
    print("A")