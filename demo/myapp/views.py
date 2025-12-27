from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import login, logout
from .models import TodoItem, Course

def home_view(request):
    courses = Course.objects.all()
    return render(request, 'home.html', {'courses': courses})

def todo_list_view(request):
    items = TodoItem.objects.all()
    return render(request, 'todo.html' , {'items': items})

def user_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = User.objects.filter(username=email).first()
        if user is not None and user.check_password(password):
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid email or password.")
            return redirect('login')
    return render(request, 'login.html')

def signup(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Basic validation
        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('signup')

        # Create user
        user = User.objects.create_user(
            username=email,
        
            password=password
        )

        # Login immediately (optional)
        login(request, user)

        return redirect('home')  
        
    return render(request, "signup.html")

def logout_view(request):
    logout(request)
    return redirect('home')

def course_page_view(request, course_id):
    course = Course.objects.get(id=course_id)
    return render(request, 'course.html', {'course': course})

def test_page_view(request):
    return render(request, 'test.html')
