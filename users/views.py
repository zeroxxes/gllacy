from django.shortcuts import render, redirect
from .forms import UserRegistrationForm, UserProfileForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import login, update_session_auth_hash


def register(request):
    form = UserRegistrationForm()
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Регистрация успешно пройдена')
        else:
            messages.error(request, 'Пожалуйста исправьте ошибки ниже')
    return render(request, 'register.html', context={'form': form})

@login_required
def editprofile(request):
    profile_form = UserProfileForm(instance=request.user)
    password_form = PasswordChangeForm(request.user)
    if request.method == 'POST':
        if 'profile_submit' in request.POST:
            profile_form = UserProfileForm(request.POST, instance=request.user)
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, 'Ваш профиль успешно обновлен')
                return redirect("edit_profile_url")
            else:
                messages.error(request, 'Пожалуйста исправьте ошибки ниже')
        elif 'password_submit' in request.POST:
            password_form = PasswordChangeForm(request.user, request.POST)
            if password_form.is_valid():
                user = password_form.save()
                update_session_auth_hash(request, user)
                messages.success(request, 'Ваш пароль успешно изменен')
                return redirect('edit_profile_url')
            else:
                messages.error(request, 'Пожалуйста исправьте ошибки ниже')

    return render(request, 'edit_profile.html', context={'profile_form': profile_form, 'password_form': password_form})