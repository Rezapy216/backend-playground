from .. import repositories as repo


def list_student(name=None):
    students = repo.list_students()
    if name:
        filtered_students = []
        for student in students:
            if name.lower() in student.get("name").lower():
                filtered_students.append(student)

        return filtered_students
    return students


def get_student(student_id):
    return repo.get_student(student_id)


def create_student(name):
    return repo.add_student(name)
