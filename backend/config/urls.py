"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.http import JsonResponse
from django.urls import path

import enrollment.views


# handler function
def health_page(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("health", health_page),
    path("students", enrollment.views.student_list),
    path("students/<int:student_id>", enrollment.views.student_detail),
    # ----------- courses ------------
    path("courses", enrollment.views.course_list),
    # ----------- enrollments ------------
    path("enrollments", enrollment.views.enrollment_list),
    path("reports/enrollments", enrollment.views.enrollment_report),
]
