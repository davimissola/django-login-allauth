from django.shortcuts import render, redirect
from autenticacao.forms import LoginForms, CadastroForms
from django.contrib.auth.models import User
from django.contrib import auth
from django.contrib.auth.decorators import login_required





def login(request):
    form = LoginForms()

    if request.method == 'POST':
        form = LoginForms(request.POST)

        if form.is_valid():
            nome = form.cleaned_data['nome']
            senha = form.cleaned_data['senha']

            usuario = auth.authenticate(request,
                                        username=nome,
                                        password=senha,
                                        )
            if usuario is not None:
                auth.login(request, usuario)
                return redirect('secreto')
            else:
                return redirect('login')

    return render(request, 'autenticacao/login.html', {'form': form})


def cadastrar(request):
    form = CadastroForms()

    if request.method == 'POST':
        form = CadastroForms(request.POST)

        if form.is_valid():
            nome = form.cleaned_data['nome']
            email = form.cleaned_data['email']
            senha = form.cleaned_data['senha']

            if User.objects.filter(username=nome).exists():
                return redirect('login')

            usuario = User.objects.create_user(username=nome,
                                               password=senha,
                                               email=email,
                                               )

            auth.login(request, usuario)
            return redirect('secreto')

    return render(request, 'autenticacao/cadastrar.html', {'form': form})


@login_required
def secreto(request):
    return render(request, 'autenticacao/secreto.html')
