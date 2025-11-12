from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def inicio_sesion(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'¡Bienvenido {user.username}!')
            return redirect('inicio')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    
    return render(request, 'usuarios/inicio_sesion.html')

def cerrar_sesion(request):
    logout(request)
    messages.success(request, 'Sesión cerrada correctamente')
    return redirect('inicio_sesion')

@login_required
def perfil_usuario(request):
    return render(request, 'usuarios/perfil.html')