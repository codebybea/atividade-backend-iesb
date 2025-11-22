# usuarios/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import FormularioCadastro


def home(request):
    if request.user.is_authenticated:
        return render(request, 'home.html', {'usuario': request.user})
    else:
        return redirect('login')


def cadastro(request):
    if request.method == 'POST':
        form = FormularioCadastro(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request, f'Bem-vindo(a), {user.username}! Cadastro realizado com sucesso.')
            return redirect('home')
    else:
        form = FormularioCadastro()

    return render(request, 'cadastro.html', {'form': form})
