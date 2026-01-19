from django.views.generic.edit import CreateView, UpdateView, ListView

from .models import Produto, Atividade, Usuario
from django.urls import reverse_lazy

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login, logout as auth_logout

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('home')  # Redirecione para a página inicial após o registro
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('home')  # Redirecione para a página inicial após o login
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout(request):
    auth_logout(request)
    return redirect('home')  # Redirecione para a página inicial após o logout



class Usuario(CreateView):
    model=Usuario
    fields=['nome','descricao']
    template_name='cadastros/form.html'
    success_url=reverse_lazy('index')

class Usuario(UpdateView):
    model=Usuario
    fields=['nome','descricao']
    template_name='cadastros/form.html'
    success_url=reverse_lazy('index')


class Produto(CreateView):
    model=Produto
    fields=['nome','descricao']
    template_name='cadastros/form.html'
    success_url=reverse_lazy('index')
    
class Produto(UpdateView):
    model=Produto
    fields=['nome','descricao']
    template_name='cadastros/form.html'
    success_url=reverse_lazy('index')

class Atividade(CreateView):
    model=Atividade
    fields=['id','descricao','pontos','detalhes']
    template_name='cadastros/form.html'
    success_url=reverse_lazy('index')
    

class Atividade(UpdateView):
    model=Atividade
    fields=['id','descricao','pontos','detalhes']
    template_name='cadastros/form.html'
    success_url=reverse_lazy('index')
    
class CampoListview(ListView):
    model=Atividade
    fields=['id','descricao','pontos','detalhes']
    template_name='cadastros/listar/campo.html'
    success_url=reverse_lazy('index')