Browser → GET → Form
Browser → POST → Validation → Save → Redirect


Browser
  ↓
URL
  ↓
View
  ↓
Form (validation)
  ↓
Model (DB save)
  ↓
View
  ↓
Response

# Django Learning Project — Day 1 to 4 Summary

## Overview
This repository is a **project-based learning journey** for Python Django, starting from the basics and progressing to **real-world CRUD applications with validation**. The exercises are designed to simulate **enterprise-level Django workflow**, suitable for someone transitioning from other IT domains (e.g., Mainframe) to Django.

---

## Day 1 — Project Setup & Hello World
**Objectives:**
- Install Python and Django
- Create a virtual environment
- Create a Django project (`mysite`)
- Run the development server locally (`localhost:8000`)
- Create a simple app (`core`) and map a `hello_world` view to a URL
- Understand basic Django structure (`manage.py`, `settings.py`, `urls.py`, views)

**Key Learning Points:**
- Django project vs app separation
- URL routing
- HttpResponse and basic views
- Localhost server testing

---

## Day 2 — Templates & Context Data
**Objectives:**
- Create HTML templates for UI rendering
- Pass data from views to templates using `context`
- Understand the Django request-response lifecycle (GET → View → Template → Browser)
- Learn best practices for organizing templates (e.g., `templates/core/`)

**Key Learning Points:**
- `render()` vs `HttpResponse`
- Dynamic template variables (`{{ name }}`)
- Clean separation of logic (views) and presentation (templates)
- Mainframe analogies: views = program logic, templates = screen

---

## Day 3 — Models, Migrations & Admin
**Objectives:**
- Create Django models to define database tables
- Use migrations (`makemigrations` & `migrate`) to create DB schema
- Register models with Django Admin
- Fetch and display data from DB in templates

**Key Learning Points:**
- Django ORM basics (`Employee.objects.all()`)
- Admin panel for CRUD without coding UI
- Data integrity and structured database workflow
- Mainframe analogies: models = tables, migrations = DDL execution

---

## Day 4 — Forms, POST Requests & Validation
**Objectives:**
- Create forms using Django `ModelForm`
- Handle POST requests to add data to DB
- Add server-side validation (`is_valid()`, `clean_<field>()`)
- Use CSRF token for security
- Implement Cancel button for user-friendly navigation

**Key Learning Points:**
- GET vs POST requests
- Form handling and validation
- Reusable templates for Add/Edit forms
- Transaction-like flow in web applications
- Mainframe analogies: input screens = forms, validation = business rules, commit = `form.save()`

---

## Summary of Skills Acquired (Day 1–4)
- Django project setup and virtual environment management
- URL routing and views
- Template rendering with context variables
- CRUD operations via Admin panel
- Forms and server-side validation
- Basic user interaction (Cancel button)
- Understanding of Django request-response lifecycle

---

**Next Steps (Planned):**
- Full CRUD with Edit/Delete
- Confirmation dialogs
- Search, filter, pagination
- Relational models (One-to-Many, Many-to-Many)
- Deployment-ready project practices

