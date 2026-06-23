# Exercise 3 - Student Performance Ranking System
def calculate_average(scores_list):
    total = 0

    for score in scores_list:
        total = total + score

    average = total / len(scores_list)
    return average


def get_grade(average):
    if average >= 70:
        grade = "A"
        remark = "Excellent"
    elif average >= 60:
        grade = "B"
        remark = "Very Good"
    elif average >= 50:
        grade = "C"
        remark = "Good"
    elif average >= 45:
        grade = "D"
        remark = "Pass"
    else:
        grade = "F"
        remark = "Fail"

    return grade, remark


def rank_students(student_data):
    results = []

    for student in student_data:
        name = student[0]
        scores = student[1]

        average = calculate_average(scores)
        grade, remark = get_grade(average)

        results.append([name, average, grade, remark])

    for i in range(len(results)):
        for j in range(i + 1, len(results)):
            if results[j][1] > results[i][1]:
                temporary = results[i]
                results[i] = results[j]
                results[j] = temporary

    print("Student Performance Ranking")
    print("Position Name Average Grade Remark")

    position = 1

    for student in results:
        name = student[0]
        average = student[1]
        grade = student[2]
        remark = student[3]

        print(position, name, round(average, 2), grade, remark)

        position = position + 1


student_data = [
    ("Emmanuel", [75, 80, 72, 78]),
    ("Faith", [82, 90, 88, 85]),
    ("Chimdinma", [60, 65, 58, 62]),
    ("Grace", [48, 52, 50, 55]),
    ("Tina", [40, 42, 38, 45])
]

rank_students(student_data)