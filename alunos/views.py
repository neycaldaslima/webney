from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .models import Aluno


def listar_alunos(request):
    alunos = Aluno.objects.all()
    return render(request, 'alunos/listar.html', {'alunos': alunos})


def cadastrar(request):
    if request.method == 'POST':
        cpf = request.POST['cpf']
        matricula = request.POST['matricula']
        if Aluno.objects.filter(cpf=cpf).exists():
            return render(request, 'alunos/cadastrar.html', {
                'erro': 'Este CPF já está cadastrado.',
            })
        if Aluno.objects.filter(matricula=matricula).exists():
            return render(request, 'alunos/cadastrar.html', {
                'erro': 'Esta matrícula já está cadastrada.',
            })
        nome = request.POST['nome']
        idade = request.POST.get('idade') or None
        email = request.POST['email']
        telefone = request.POST['telefone']
        endereco = request.POST['endereco']
        
        aluno = Aluno(
            cpf=cpf,
            matricula=matricula,
            nome=nome,
            idade=idade,
            email=email,
            telefone=telefone,
            endereco=endereco,
        )
        aluno.save()
        return redirect('listar_alunos')
    return render(request, 'alunos/cadastrar.html')

def pesquisar(request):
    nome = request.GET.get('nome', '')
    alunos = Aluno.objects.filter(nome__icontains=nome)
    return render(request, 'alunos/pesquisar.html', {
        'alunos': alunos,
        'nome': nome,
    })

def atualizar(request, cpf):
    aluno = get_object_or_404(Aluno, cpf=cpf)
    if request.method == 'POST':
        aluno.matricula = request.POST['matricula']
        aluno.nome = request.POST['nome']
        aluno.idade = request.POST.get('idade') or None
        aluno.email = request.POST['email']
        aluno.telefone = request.POST['telefone']
        aluno.endereco = request.POST['endereco']
        aluno.save()
        return redirect('pesquisar_alunos')
    return render(request, 'alunos/atualizar.html', {'aluno': aluno})


def excluir(request, cpf):
    if request.method == 'POST':
        deleted_count, _ = Aluno.objects.filter(cpf=cpf).delete()
        if deleted_count:
            messages.success(request, 'Aluno excluído com sucesso.')
        else:
            messages.error(request, 'Aluno não encontrado ou já excluído.')
        return redirect('pesquisar_alunos')

    aluno = Aluno.objects.filter(cpf=cpf).first()
    if aluno is None:
        messages.error(request, 'Aluno não encontrado ou já excluído.')
        return redirect('pesquisar_alunos')

    return render(request, 'alunos/excluir.html', {'aluno': aluno})

