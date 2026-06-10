from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

# Главная страница
def index(request):
    return render(request, 'index/main.html')

# Страница курсов
def courses(request):
    return render(request, 'index/courses.html')

# Авторизация пользователя
def authorization(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home_page')  # Перенаправление после успешного входа
        else:
            return render(request, 'index/authorization.html', {'error': 'Неправильный логин или пароль'})

    return render(request, 'index/authorization.html')  # Обработка GET-запроса

# Регистрация пользователя
def registration(request):
    return render(request, 'index/registration.html')

# Главная страница после входа
def home_page(request):
    return render(request, 'index/home.html')

def lecture_py(request):
    return render(request, 'index/lecture_py.html')

def lecture_detail(request, lecture_id):
    return render(request, f'pylectures/lecture_{lecture_id}.html')

