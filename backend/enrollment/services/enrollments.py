from django.db import IntegrityError, transaction


from .. import repositories as repo


class NotFoundError(Exception):
    pass


class DuplicateError(Exception):
    pass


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
