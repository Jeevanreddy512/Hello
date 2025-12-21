from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def hello_world(request):
    return HttpResponse("Hello, World! from Django")

def greet(request, name):
    return HttpResponse(f"Hello, {name}!")