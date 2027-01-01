from .. import repositories as repo


def list_courses():
    return repo.list_courses()


def create_course(title):
    return repo.add_course(title)


def get_course(course_id):
    return repo.get_course(course_id)
