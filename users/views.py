
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from .forms import CustomRegisterForm, CustomLoginForm
from .models import CustomUser


def register_view(request):
    if request.method == 'POST':
        form = CustomRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/profile/')
    else:
        form = CustomRegisterForm()

    return render(request, 'register.html', {'form': form})


def auth_login_view(request):
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('/profile/')
    else:
        form = CustomLoginForm(request)

    return render(request, 'login.html', {'form': form})


@login_required(login_url='/login/')
def profile_view(request):
    user = CustomUser.objects.get(id=request.user.id)
    return render(request, 'profile.html', {'user': user})


def auth_logout_view(request):
    logout(request)
    return redirect('/login/')
