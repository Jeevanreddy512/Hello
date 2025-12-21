from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from .models import Employee

def hello_world(request):
    return HttpResponse("Hello, World! from Django")

def greet(request, name):
    return HttpResponse(f"Hello, {name}!")

def welcome(request):
    context = {
        'name': 'Django User',
        'experience': '5',
        'Technology': 'Mainframe -> Django',
    }
    return render(request, 'core\welcome.html', context)

def employee_list(request):
    employees = Employee.objects.all()
    context = {
        'employees': employees
    }
    return render(request, 'core/employees.html', context)