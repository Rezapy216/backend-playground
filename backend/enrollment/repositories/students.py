from ..models import Student


def list_students():
    return list(Student.objects.values("id", "name"))


def get_student(student_id):
    student = Student.objects.filter(id=student_id).values("id", "name").first()
    return student


def add_student(name):
    new_student = Student.objects.create(name=name)
    return {"id": new_student.id, "name": new_student.name}
