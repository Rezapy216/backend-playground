from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .. import services
from ..forms import CourseCreateForm

import json


@csrf_exempt
def course_list(request):
    if request.method == "GET":
        courses = services.list_courses()
        return JsonResponse({"courses": courses}, status=200)

    if request.method == "POST":
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse(
                {"details": "course title is not valid name"}, status=422
            )

        form = CourseCreateForm(body)
        if not form.is_valid():
            return JsonResponse({"errors": form.errors.get_json_data()}, status=422)

        new_course = services.create_course(form.cleaned_data["title"])
        return JsonResponse(new_course, status=201)
