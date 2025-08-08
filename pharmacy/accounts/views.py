from django.contrib.auth.models import User
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import UserProfile


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role', UserProfile.ROLE_STAFF)
        if not username or not password:
            messages.error(request, 'Username and password are required')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
        else:
            user = User.objects.create_user(username=username, password=password)
            UserProfile.objects.create(user=user, role=role)
            login(request, user)
            return redirect('dashboard:home')
    return render(request, 'accounts/register.html')
