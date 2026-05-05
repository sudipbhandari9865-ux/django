from django.shortcuts import render
from .models import Student

def home(request):
    
    # select * from Student
    students=Student.objects.all()

    student = Student.objects.get(id=1)
    
    context={
        "students":students,
        "student":student
    }
    return render(request, "home.html",context)