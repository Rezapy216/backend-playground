from django.core.management.base import BaseCommand

from ...models import Student, Enrollment, Course


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        for i in range(1, 4):
            student, _ = Student.objects.get_or_create(name=f"student_{i}")
            course, _ = Course.objects.get_or_create(title=f"course_{i}")
            Enrollment.objects.get_or_create(student=student, course=course)
        self.stdout.write("crating fake data completed")
