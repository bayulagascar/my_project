student_scores = {
    "Harry": 81, 
    "Ron": 78, 
    "Hermonie": 99,
    "Draco": 74,
    "Novile": 62,
}
student_grades= {}
for student in student_scores:
    score = student_scores[student]
    if score > 90:
        student_grades[student] = "outstanding"
        #print(student_grades)
    elif score > 80:
        student_grades[student] = "exceed expectation"
    elif score > 70:
        student_grades[student] = "acceptable"
    else:
       score < 70
       student_grades[student] = "failed"
print(student_grades)

      