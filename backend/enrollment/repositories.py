students = [{"id": 1, "name": "Ali"}]


def list_students():
    return students


def get_student(student_id):
    for student in students:
        if student.get("id") == student_id:
            return student
    return None


def add_student(name):
    new_student = {"id": students[-1].get("id") + 1, "name": name}
    students.append(new_student)
    return new_student


# ----------- courses ------------
courses = [{"id": 1, "title": "Math"}]


def list_courses():
    return courses


def add_course(title):
    if len(courses) != 0:
        new_course = {"id": courses[-1].get("id") + 1, "title": title}
        courses.append(new_course)
        return new_course

    new_course = {"id": 1, "title": title}
    courses.append(new_course)
    return new_course


def get_course(course_id):
    for course in courses:
        if course.get("id") == course_id:
            return course
    return None


# ----------- enrollments ------------
enrollments = []


def add_enrollments(student_id, course_id):
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": student_id,
        "course_id": course_id,
    }
    enrollments.append(new_enrollment)
    return new_enrollment


def find_enrollment(student_id, course_id):

    for enrollment in enrollments:

        student = enrollment.get("student_id")
        course = enrollment.get("course_id")

        if student == student_id and course == course_id:
            return enrollment

    return None
