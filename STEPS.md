DAY 4 — Forms, POST Requests & Validation

🎯 Today’s goal

✔ Create a form in UI
✔ Handle POST requests
✔ Save data to DB
✔ Validate input properly

Time needed: ~75–90 minutes

🧠 Core concept (understand first)

Until now:

Browser → GET → View → Template

Today:

Browser → GET → Form
Browser → POST → Validation → Save → Redirect


This is fundamental web knowledge.

🔹 STEP 1: Create a Django Form

Create file core/forms.py:

from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'technology', 'experience', 'joined_date']


Why ModelForm?
👉 Django auto-handles:

HTML

Validation

DB save

🔹 STEP 2: Create View for Form (GET + POST)

Edit core/views.py:

from django.shortcuts import render, redirect
from .forms import EmployeeForm

def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/employees/')
    else:
        form = EmployeeForm()

    return render(request, 'core/add_employee.html', {'form': form})

🔹 STEP 3: Create Template for Form

Create core/templates/core/add_employee.html:

<h2>Add Employee</h2>

<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Save</button>
</form>


🛡️ csrf_token is mandatory for POST.

🔹 STEP 4: Add URL Mapping

Edit mysite/urls.py:

from core.views import add_employee

urlpatterns = [
    path('admin/', admin.site.urls),
    path('employees/', employee_list),
    path('add-employee/', add_employee),
]

🔹 STEP 5: Test the Flow

Open:

http://127.0.0.1:8000/add-employee/


Submit form

You should be redirected to:

/employees/


New record should appear 🎉

🔹 STEP 6: Add Validation Rule (Real-world)

Update core/forms.py:

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'technology', 'experience', 'joined_date']

    def clean_experience(self):
        exp = self.cleaned_data['experience']
        if exp < 0:
            raise forms.ValidationError("Experience cannot be negative")
        return exp


Test:

Enter -5

Form should show error ❌

🧠 Why this matters

Many beginners:

Skip validation

Put logic in template

Break data integrity

You didn’t. That’s senior behavior.

🧪 Your Task (Must do)

Add validation:

name should be at least 3 characters

After save:

Show message “Employee added successfully”
(hint: Django messages framework)

Add Cancel button → redirect to /employees/

🔜 DAY 5 (Preview)

Update & Delete (full CRUD)

URL parameters

Handling object not found (404)

Reply “Done Day 4” when finished
or paste the error — debugging is part of mastery 🔧

Guide me how to add Cancel Button

Great question 👍
This is a real project detail, not a beginner doubt. Let’s do it cleanly and correctly.

You want:

Cancel button → no save → go back to /employees/

There are two correct ways. I’ll show the recommended one first.

✅ BEST & SIMPLE WAY (Recommended)
🔹 Step 1: Add Cancel button as a link (no POST)

Edit core/templates/core/add_employee.html:

<h2>Add Employee</h2>

<form method="post">
    {% csrf_token %}
    {{ form.as_p }}

    <button type="submit">Save</button>

    <a href="/employees/" style="margin-left:10px;">
        <button type="button">Cancel</button>
    </a>
</form>

✅ Why this is correct

Cancel is not a form action

No POST

No validation

No accidental DB save

This is how most real Django projects do it.

⚠️ Common WRONG approach (avoid this)

❌ Don’t do this:

<button type="submit" name="cancel">Cancel</button>


Why?

It still submits the form

You must write extra backend logic

Easy to introduce bugs

✅ PROFESSIONAL WAY (cleaner URLs)

Let’s slightly improve your code (optional but good habit).

Step 2: Use url tag instead of hardcoding

Edit mysite/urls.py:

path('employees/', employee_list, name='employee_list'),
path('add-employee/', add_employee, name='add_employee'),


Update template:

<a href="{% url 'employee_list' %}">
    <button type="button">Cancel</button>
</a>


👉 This avoids broken links if URL changes later.