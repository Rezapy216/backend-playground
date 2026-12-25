from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .forms import StudentCreateForm, StudentFilterForm

import json

students = [
    {"id": 1, "name": "Ali"}
]


@csrf_exempt
def student_list(request):
    print("view")
    if request.method == "GET":
        form = StudentFilterForm(request.GET)
        
        if not form.is_valid():
            return JsonResponse({"errors": form.errors.get_json_data()}, status=422)

        name = form.cleaned_data["name"] 
        if name:
            filtered_students = []
            for student in students:
                if name.lower() in student.get('name').lower():
                    filtered_students.append(student)
                            
            return JsonResponse({"students": filtered_students})

        return JsonResponse({"students": students})
    if request.method == "POST":
        body = json.loads(request.body)
        form = StudentCreateForm(body)
        if not form.is_valid():
            return JsonResponse({"errors": form.errors.get_json_data()}, status=422)
        else:
            
            new_student = {"id": students[-1].get('id')+1 , "name": form.cleaned_data["name"]}
            students.append(new_student)
            return JsonResponse(new_student, status=201)
        
def student_detail(request, student_id):
    for student in students:
        if student.get("id") == student_id:
            return JsonResponse(data=student)
    return JsonResponse(data={"details": "student dose not exist"},status=404)