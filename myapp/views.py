from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login , logout


def home(request):
    students = Student.objects.all()

    return render(request, 'view.html', {'students': students})


def add_students(request):

    if request.method == "POST":

        name = request.POST.get('name')
        age = request.POST.get('age')
        course = request.POST.get('course')

        if not name or not age or not course:
            messages.error(request, 'All fields are required')

            return redirect('add_students')

        Student.objects.create(
            name=name,
            age=int(age),
            course=course,
        )

        messages.success(request, "Student added successfully")

        return redirect('home')

    return render(request, 'add_students.html')


def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":

        student.delete()

        messages.success(request, "Student deleted successfully")

        return redirect('home')

    return render(request, 'delete_student.html', {'student': student})


def update_students(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":

        student.name = request.POST.get('name')
        student.age = int(request.POST.get('age'))
        student.course = request.POST.get('course')

        student.save()

        messages.success(request, "Student updated successfully")

        return redirect('home')

    return render(request, 'update_students.html', {'student': student})

def register(request):

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, "All fields are required")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        User.objects.create_user(username=username, password=password)
        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'register.html')


def user_login(request):

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')

    
            

