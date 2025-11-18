score_dict = {
    '001': (100,88,81),
    '002': (77,94,85),
    '003': (80,52,99)
    }

for student_number in score_dict:
    chinese, math, english = score_dict[student_number]
    total_score = chinese + math + english
    if total_score >= 240:
        grade = '优'
    elif total_score >= 180:
        grade = '良'
    else:
        grade = '差'
    print(student_number, score_dict[student_number], grade)
