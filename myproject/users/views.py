from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, get_user_model


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not username:
            error_message = 'Username is required.'
            return render(request, 'register.html', {'error_message': error_message})

        if password != confirm_password:
            error_message = 'Passwords do not match.'
            return render(request, 'register.html', {'error_message': error_message})

        if get_user_model().objects.filter(username=username).exists():
            error_message = 'Username already exists.'
            return render(request, 'register.html', {'error_message': error_message})

        get_user_model().objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('welcome')

        error_message = 'Invalid username or password.'
        return render(request, 'login.html', {'error_message': error_message})

    return render(request, 'login.html')


def welcome(request):
    return render(request, 'welcome.html', {'user': request.user})
