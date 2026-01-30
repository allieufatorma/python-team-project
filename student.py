def average_grade():
    if len(students) == 0:
        print("Not student yet")
        return
    avg = sum(student['grade'] for student in students) / len(students)
    print(f"Average grade: {avg}")
        