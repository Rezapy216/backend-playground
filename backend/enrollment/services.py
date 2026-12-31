from django.db import IntegrityError, transaction
from . import repositories as repo


class NotFoundError(Exception):
    pass


class DuplicateError(Exception):
    pass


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


# ----------- courses ------------


def list_courses():
    return repo.list_courses()


def create_course(title):
    return repo.add_course(title)


def get_course(course_id):
    return repo.get_course(course_id)


# ----------- enrollments ------------


def create_enrollment(student_id, course_id):
    if not repo.get_student(student_id) or not repo.get_course(course_id):
        raise NotFoundError({"details": "student or course does not exist"})

    if repo.find_enrollment(student_id, course_id):
        raise DuplicateError({"details": "this enrollment already exists"})

    try:
        with transaction.atomic():
            return repo.add_enrollments(student_id, course_id)
    except IntegrityError as e:
        if "unique_student_course" in str(e):
            raise DuplicateError("this enrollment already exists")
        raise

def enrollment_report(student_id=None):
    report = repo.enrollment_report(student_id)
    return report
            