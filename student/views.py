from django.shortcuts import render, redirect
from .models import Student, Course
from .forms import *
from django.contrib.auth import authenticate
from django.contrib import messages


# def login_required_custom(function):
#     def wrapper(request, *args, **kwargs):
#         if not request.user.is_authenticated:
#             return redirect('student:signup')  
#         return function(request, *args, **kwargs)
#     return wrapper
# Home page
# @login_required_custom
def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})

# Add Student
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student:home')
    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form': form})

# Edit Student
def edit_student(request, id):
    student =Student.objects.get(id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student:home')
    else:
        form = StudentForm(instance=student)
    return render(request, 'edit_student.html', {'form': form})

# Delete Student
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('student:home')

# Manage Courses
def manage_courses(request):
    courses = Course.objects.all()
    return render(request, 'manage_courses.html', {'courses': courses})

def add_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student:manage_courses')
    else:
        form = CourseForm()
    return render(request, 'add_courses.html', {'form': form})
def delete_course(request, id):
    C= Course.objects.get(id=id)
    C.delete()
    return redirect('student:manage_courses')

# Registration
def signup(request):
    if request.method=='POST':
        form=signupForm(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, '🎉 Registration successful! You can now log in.')
            return redirect('student:login')
            
    else:
        form=signupForm()
    return render(request,'signup.html',{'form': form})

def login(request):
    if request.method=='POST':
        form=loginForm(request.POST)
        if form.is_valid():
            u_name=form.cleaned_data['username']
            psw=form.cleaned_data['password']
            user=authenticate(username=u_name,password=psw)

            if user is not None:
                return redirect('student:home')
            else:
                form.add_error(None,"Invalid username and password")
        
    else:
        form=loginForm()
    return render(request,'login.html',{'form': form})

def reset_password(request):
    if request.method == 'POST':
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            try:
                user = User.objects.get(username=username)
                user.set_password(password)
                user.save()
                messages.success(request, 'Password updated successfully. You can login now.')
                return redirect('login:login')
            except User.DoesNotExist:
                form.add_error('username', 'Username does not exist.')

    else:
        form = ResetPasswordForm()
    return render(request, 'resetpswd.html', {'form': form})







