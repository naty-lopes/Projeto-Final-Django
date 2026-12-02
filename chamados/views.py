from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User, Group
from django.contrib import messages
from .forms import CadastroForm, ChamadoForm, ComentarioForm
from .models import Chamado


# Verificar administrador

def eh_administrador(user):
    return user.is_superuser or user.groups.filter(
        name='administrador'
    ).exists()


# Página inicial

def inicio(request):
    return render(request, 'inicio.html')


# Cadastro de usuários

def cadastro(request):
    form = CadastroForm(request.POST or None)

    if form.is_valid():
        user = form.save()

        grupo, criado = Group.objects.get_or_create(
            name='usuario'
        )

        user.groups.add(grupo)

        login(request, user)

        return redirect('painel')

    return render(request, 'form.html', {
        'form': form,
        'titulo': 'Criar conta'
    })


# Painel de chamados

@login_required
def painel(request):
    administrador = eh_administrador(request.user)

    if administrador:
        qs = Chamado.objects.all()
    else:
        qs = Chamado.objects.filter(
            solicitante=request.user
        )

    return render(request, 'painel.html', {
        'chamados': qs,
        'total': qs.count(),
        'abertos': qs.filter(status='Aberto').count(),
        'andamento': qs.filter(status='Em andamento').count(),
        'resolvidos': qs.filter(status='Resolvido').count(),
        'administrador': administrador
    })


# Abrir chamado

@login_required
def novo(request):
    form = ChamadoForm(request.POST or None)

    if form.is_valid():
        obj = form.save(commit=False)

        obj.solicitante = request.user

        obj.save()

        return redirect('painel')

    return render(request, 'form.html', {
        'form': form,
        'titulo': 'Abrir chamado'
    })


# Detalhes e comentários

@login_required
def detalhe(request, pk):
    obj = get_object_or_404(Chamado, pk=pk)

    if not eh_administrador(request.user):
        if obj.solicitante != request.user:
            return redirect('painel')

    form = ComentarioForm(request.POST or None)

    if form.is_valid():
        c = form.save(commit=False)

        c.chamado = obj
        c.autor = request.user

        c.save()

        return redirect('detalhe', pk=pk)

    return render(request, 'detalhe.html', {
        'chamado': obj,
        'form': form
    })


# Administração de chamados

@login_required
def administrar(request):

    if not eh_administrador(request.user):
        return redirect('painel')

    if request.method == 'POST':

        obj = get_object_or_404(
            Chamado,
            pk=request.POST.get('pk')
        )

        status = request.POST.get('status')
        prioridade = request.POST.get('prioridade')

        if status not in ['Aberto', 'Em andamento', 'Resolvido']:
            messages.error(request, 'Status inválido.')
            return redirect('administrar')

        if prioridade not in ['Baixa', 'Média', 'Alta']:
            messages.error(request, 'Prioridade inválida.')
            return redirect('administrar')

        obj.status = status
        obj.prioridade = prioridade

        obj.save()

        messages.success(request, 'Chamado atualizado.')

        return redirect('administrar')

    return render(request, 'admin_chamados.html', {
        'chamados': Chamado.objects.all()
    })


# Sair do sistema

def sair(request):
    logout(request)

    return redirect('inicio')


# Excluir chamado

@login_required
def excluir_chamado(request, pk):

    if not eh_administrador(request.user):
        return redirect('painel')

    chamado = get_object_or_404(Chamado, pk=pk)

    if request.method == 'POST':

        chamado.delete()

        messages.success(
            request,
            'Chamado excluído com sucesso.'
        )

        return redirect('administrar')

    return render(request, 'confirmar_exclusao.html', {
        'chamado': chamado
    })
