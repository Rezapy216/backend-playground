from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .. import services
from ..forms import StudentCreateForm, StudentFilterForm


import json


@csrf_exempt
def student_list(request):
    print("view")
    if request.method == "GET":
        form = StudentFilterForm(request.GET)

        if not form.is_valid():
            return JsonResponse({"errors": form.errors.get_json_data()}, status=422)

        students = services.list_student()
        return JsonResponse({"students": students}, status=200)

    if request.method == "POST":
        body = json.loads(request.body)
        form = StudentCreateForm(body)
        if not form.is_valid():
            return JsonResponse({"errors": form.errors.get_json_data()}, status=422)
        else:

            new_student = services.create_student(form.cleaned_data["name"])
            return JsonResponse(new_student, status=201)


def student_detail(request, student_id):

    student = services.get_student(student_id)
    if student is None:
        return JsonResponse({"details": "student does not exist"}, status=404)

    return JsonResponse(student)
