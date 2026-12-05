from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .models import Professor


def listar_professores(request):
    """Mostra os professores cadastrados em ordem alfabética."""
    professores = Professor.objects.all().order_by('nome')
    return render(request, 'professores/listar.html', {
        'professores': professores,
    })


def cadastrar_professor(request):
    """Exibe o formulário e cadastra um professor enviado por POST."""
    if request.method == 'POST':
        cpf = request.POST['cpf']
        matricula = request.POST['matricula']

        # CPF e matrícula devem identificar um único professor.
        if Professor.objects.filter(cpf=cpf).exists():
            return render(request, 'cadastrar.html', {
                'erro': 'Este CPF já está cadastrado.',
            })
        if Professor.objects.filter(matricula=matricula).exists():
            return render(request, 'cadastrar.html', {
                'erro': 'Esta matrícula já está cadastrada.',
            })

        Professor.objects.create(
            cpf=cpf,
            matricula=matricula,
            nome=request.POST['nome'],
            idade=request.POST.get('idade') or None,
            email=request.POST['email'],
            telefone=request.POST['telefone'],
            endereco=request.POST['endereco'],
        )
        messages.success(request, 'Professor cadastrado com sucesso.')
        return redirect('listar_professores')

    return render(request, 'cadastrar.html')


def pesquisar_professores(request):
    """Pesquisa professores pelo nome, aceitando correspondências parciais."""
    nome = request.GET.get('nome', '')
    professores = (
        Professor.objects
        .filter(nome__icontains=nome)
        .order_by('nome')
    )
    return render(request, 'professores/pesquisar.html', {
        'professores': professores,
        'nome': nome,
    })


def atualizar_professor(request, cpf):
    """Exibe os dados do professor e salva as alterações enviadas por POST."""
    professor = get_object_or_404(Professor, cpf=cpf)
    if request.method == 'POST':
        matricula = request.POST['matricula']

        # A matrícula pode ser mantida, mas não pode pertencer a outro professor.
        if Professor.objects.filter(matricula=matricula).exclude(cpf=cpf).exists():
            return render(request, 'professores/atualizar.html', {
                'professor': professor,
                'erro': 'Esta matrícula já está cadastrada.',
            })

        professor.matricula = matricula
        professor.nome = request.POST['nome']
        professor.idade = request.POST.get('idade') or None
        professor.email = request.POST['email']
        professor.telefone = request.POST['telefone']
        professor.endereco = request.POST['endereco']
        professor.save()
        return redirect('pesquisar_professores')

    return render(request, 'professores/atualizar.html', {
        'professor': professor,
    })


def excluir_professor(request, cpf):
    """Pede confirmação por GET e exclui o professor somente por POST."""
    professor = get_object_or_404(Professor, cpf=cpf)
    if request.method == 'POST':
        professor.delete()
        return redirect('pesquisar_professores')
    return render(request, 'professores/excluir.html', {
        'professor': professor,
    })
