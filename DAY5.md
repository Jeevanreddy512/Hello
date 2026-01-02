DAY 5 — Edit + Delete (CRUD Complete)

Goal today:

✔ Add Edit button → update employee
✔ Add Delete button → confirm before deletion
✔ Show changes on /employees/ list

Time needed: ~90 minutes

🔹 STEP 1: Update employee_list.html to add buttons

Open core/templates/core/employees.html:

<h2>Employee List</h2>
<table border="1" cellpadding="5">
    <tr>
        <th>Name</th>
        <th>Technology</th>
        <th>Experience</th>
        <th>Joined Date</th>
        <th>Actions</th>
    </tr>
    {% for emp in employees %}
    <tr>
        <td>{{ emp.name }}</td>
        <td>{{ emp.technology }}</td>
        <td>{{ emp.experience }}</td>
        <td>{{ emp.joined_date }}</td>
        <td>
            <a href="{% url 'edit_employee' emp.id %}"><button>Edit</button></a>
            <a href="{% url 'delete_employee' emp.id %}" 
               onclick="return confirm('Are you sure you want to delete this employee?');">
               <button>Delete</button>
            </a>
        </td>
    </tr>
    {% endfor %}
</table>

<a href="{% url 'add_employee' %}"><button>Add New Employee</button></a>


✅ Key points:

confirm() pops up browser dialog before delete

Buttons are links to views

URL names used for flexibility

🔹 STEP 2: Create Edit View

Open core/views.py:

from django.shortcuts import get_object_or_404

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


Notes:

Reusing add_employee.html for both Add & Edit

Pre-fills form with existing data

🔹 STEP 3: Create Delete View

In core/views.py:

def delete_employee(request, emp_id):
    employee = get_object_or_404(Employee, id=emp_id)
    employee.delete()
    return redirect('employee_list')
🔹 STEP 4: Update URLs

Edit mysite/urls.py:

path('employees/', employee_list, name='employee_list'),
path('add-employee/', add_employee, name='add_employee'),
path('edit-employee/<int:emp_id>/', edit_employee, name='edit_employee'),
path('delete-employee/<int:emp_id>/', delete_employee, name='delete_employee'),

🔹 STEP 5: Test the flow

Go to /employees/

Click Edit → form pre-filled → submit → list updated

Click Delete → confirmation → record deleted

Add new → works as before

🎉 You now have full CRUD with validation and confirmation.