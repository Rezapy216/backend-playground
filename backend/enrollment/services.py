from . import repositories as repo


# services.py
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
    student = get_student(student_id)
    course = get_course(course_id)
    enrollment = repo.find_enrollment(student_id, course_id)

    if enrollment:
        raise DuplicateError({"details": "this enrollment already exists"})

    if not course:
        raise NotFoundError({"details": "course dose not exist"})

    if not student:
        raise NotFoundError({"details": "student dose not exist"})

    return repo.add_enrollments(student_id, course_id)
