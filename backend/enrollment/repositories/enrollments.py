from ..models import Enrollment


def add_enrollments(student_id, course_id):
    new_enrollment = Enrollment.objects.create(
        student_id=student_id, course_id=course_id
    )
    return {
        "id": new_enrollment.id,
        "student_id": new_enrollment.student_id,
        "course_id": new_enrollment.course_id,
    }


def find_enrollment(student_id, course_id):
    enrollment = (
        Enrollment.objects.filter(course_id=course_id, student_id=student_id)
        .values("id", "student_id", "course_id")
        .first()
    )
    return enrollment


def enrollment_report(student_id=None):
    qs = Enrollment.objects.values("student__name", "course__title")

    if student_id is not None:
        qs = qs.filter(student_id=student_id)

    return list(qs.order_by("student__name"))
