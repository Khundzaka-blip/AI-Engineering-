from faker import Faker

fake = Faker()

def generate_student(student_id: int):
    student = {
        "id": student_id,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "age": fake.random_int(min=18, max=30),
    }

    return student

def generate_students(count: int):
    students = []

    for i in range(1, count + 1):
        students.append(generate_student(i))

    return students 

print(generate_students(5))