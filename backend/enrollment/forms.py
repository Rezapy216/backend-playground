from django import forms


class StudentCreateForm(forms.Form):
    name = forms.CharField()


class StudentFilterForm(forms.Form):
    name = forms.CharField(max_length=50, required=False)


class CourseCreateForm(forms.Form):
    title = forms.CharField(max_length=50)


class EnrollmentCreateForm(forms.Form):
    student_id = forms.IntegerField(min_value=1)
    course_id = forms.IntegerField(min_value=1)


class ReportFilterForm(forms.Form):
    student_id = forms.IntegerField(min_value=1, required=False)
