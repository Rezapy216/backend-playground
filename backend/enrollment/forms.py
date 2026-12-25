from django import forms


class StudentCreateForm(forms.Form):
    name = forms.CharField()
    
class StudentFilterForm(forms.Form):
    name = forms.CharField(max_length=50, required=False)