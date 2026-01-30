#add student
students = []
def add_student(name,grade):
    students.append({"name": name, "grade": grade})    
def list_students():
    for student in students:
        print(f"Name: {student['name']}, Grade: {student['grade']}")

#example
add_student("Alice", 85)
list_students()