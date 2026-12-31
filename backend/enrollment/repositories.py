from .models import Student, Course, Enrollment


def list_students():
    return list(Student.objects.values("id", "name"))


def get_student(student_id):
    student = Student.objects.filter(id=student_id).values("id", "name").first()
    return student


def add_student(name):
    new_student = Student.objects.create(name=name)
    return {"id": new_student.id, "name": new_student.name}


# ----------- courses ------------
def list_courses():
    return list(Course.objects.values("id", "title"))


def add_course(title):
    new_course = Course.objects.create(title=title)
    return {"id": new_course.id, "title": new_course.title}


def get_course(course_id):
    course = Course.objects.filter(id=course_id).values("id", "title").first()

    return course


# ----------- enrollments ------------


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