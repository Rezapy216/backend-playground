from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from . import services
from .forms import (
    StudentCreateForm,
    StudentFilterForm,
    CourseCreateForm,
    EnrollmentCreateForm,
    ReportFilterForm,
)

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


# ----------- courses ------------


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


# ----------- enrollments ------------


@csrf_exempt
def enrollment_list(request):
    if request.method == "POST":
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"details": "invalid JSON body"}, status=422)

        form = EnrollmentCreateForm(body)
        if not form.is_valid():
            return JsonResponse({"errors": form.errors.get_json_data()}, status=422)

        try:
            new_enrollment = services.create_enrollment(
                form.cleaned_data["student_id"], form.cleaned_data["course_id"]
            )
            return JsonResponse(new_enrollment, status=201)

        except services.DuplicateError:
            return JsonResponse(
                {"details": "this enrollment already exists"}, status=409
            )

        except services.NotFoundError:
            return JsonResponse(
                {"details": "student or course dose not found"}, status=404
            )

def enrollment_report(request):
    if request.method == "GET":
        form = ReportFilterForm(request.GET)
        
        if not form.is_valid():
            return JsonResponse({"errors": form.errors.get_json_data()}, status=422)
           
        
        enrollment_report = services.enrollment_report(form.cleaned_data["student_id"])
        
        if not enrollment_report:
            return JsonResponse({"details": "student dose not found"}, status=404)
        
        return JsonResponse({"report": enrollment_report}, status=200)