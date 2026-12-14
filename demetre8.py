from faker import Faker

fake = Faker()


def generate_student(student_id: int) -> dict[str, int | str]:
    return {
        "ID": student_id,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "age": fake.random_int(min=18, max=80),
    }


def generate_students(count: int) -> list[dict[str, int | str]]:
    if count < 0:
        return []
    return [generate_student(student_id) for student_id in range(1, count + 1)]


# ტესტირება
single_student = generate_student(10)
print("ერთი სტუდენტი:", single_student)

students_list = generate_students(5)
print("სტუდენტების სია:")
for student in students_list:
    print(student)