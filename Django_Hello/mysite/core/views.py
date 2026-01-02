from django.shortcuts import render, redirect
from .forms import EmployeeForm
from django.shortcuts import get_object_or_404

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
    return render(request, 'core/welcome.html', context)

def employee_list(request):
    employees = Employee.objects.all()
    context = {
        'employees': employees
    }
    return render(request, 'core/employees.html', context)

#Day4: Form Handling and Model Integration
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/employees/')
    else:
        form = EmployeeForm()

    return render(request, 'core/add_employee.html', {'form': form})

#Day5: Update and Delete Functionality


def edit_employee(request, emp_id):
    employee = get_object_or_404(Employee, id=emp_id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'core/add_employee.html', {'form': form})

def delete_employee(request, emp_id):
    employee = get_object_or_404(Employee, id=emp_id)
    employee.delete()
    return redirect('employee_list')

