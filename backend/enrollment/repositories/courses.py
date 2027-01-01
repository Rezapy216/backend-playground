from ..models import Course


def list_courses():
    return list(Course.objects.values("id", "title"))


def add_course(title):
    new_course = Course.objects.create(title=title)
    return {"id": new_course.id, "title": new_course.title}


def get_course(course_id):
    course = Course.objects.filter(id=course_id).values("id", "title").first()

    return course
