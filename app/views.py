from django.shortcuts import render, redirect
from app.models import Biblioteca
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required(login_url = 'entrar')
def index(request):
    dados = Biblioteca.objects.all()
    return render (request, 'index.html', {'ricota': dados})

def comentario(request, id):
    dados = Biblioteca.objects.get(id=id)
    if request.method == "POST":
        titulo = request.POST.get('titulo')
        autor = request.POST.get('autor')
        ano = request.POST.get('ano')
        obj = Biblioteca(titulo=titulo, autor=autor, ano=ano)
        obj.save()
        return redirect ('index')
    return render (request, 'inserir.html')
    

def inserir(request):
    if request.method == "POST":
        titulo = request.POST.get('titulo')
        autor = request.POST.get('autor')
        ano = request.POST.get('ano')
        obj = Biblioteca(titulo=titulo, autor=autor, ano=ano)
        obj.save()
        return redirect ('index')
    return render (request, 'inserir.html')

def deletar(request, id):
    dados = Biblioteca.objects.get(id=id)
    dados.delete()
    return redirect ('index')


def editar(request, id):                                                               
    if request.method == "POST":
        titulo = request.POST.get('titulo')
        autor = request.POST.get('autor')
        ano = request.POST.get('ano')
        alt = Biblioteca.objects.get(id=id)
        alt.titulo = titulo
        alt.autor = autor
        alt.ano = ano
        alt.save()
        return redirect ('index')
    dados = Biblioteca.objects.get(id=id)
    return render (request, 'editar.html', {'pao': dados})

def entrar(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        usuario = authenticate(username=email, password=senha)
        if usuario is not None:
            login(request, usuario)
            return redirect(index)
    return render (request, 'entrar.html')

def sair(request):
    logout (request)
    return redirect(index)

