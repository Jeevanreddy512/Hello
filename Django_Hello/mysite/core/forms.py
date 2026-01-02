from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'technology', 'experience']

    def clean_experience(self):
        exp = self.cleaned_data['experience']
        name = self.cleaned_data['name']
        if exp < 0:
            raise forms.ValidationError("Experience cannot be negative")
        if len(name) < 3:
            raise forms.ValidationError("Inconsistent data: Name too short ")
        return exp