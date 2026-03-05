from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib import messages

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # login automático al registrarse
            messages.success(request, f"Cuenta creada exitosamente. Bienvenido {user.username}")
            return redirect('app:index')
        else:
            messages.error(request, "Error al crear la cuenta")
    else:
        form = UserCreationForm()
    
    return render(request, 'authentication/pages/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Bienvenido {user.username}")
            return redirect('app:index')
        else:
            messages.error(request, "Las credenciales son incorrectas")
    else:
        form = AuthenticationForm()

    return render(request, 'authentication/pages/login.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':  # siempre POST por seguridad
        logout(request)
        messages.success(request, "Sesión cerrada correctamente")
    return redirect('app:index')