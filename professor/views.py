from django.shortcuts import redirect, render
from .models import professor


def listar_professores(request):
    professores = professor.objects.all()
    return render(request, 'professores/listar.html', {'professores': professores})


def pesquisar(request):
    nome = request.GET.get('nome', '')
    professores = professor.objects.filter(nome__icontains=nome)
    return render(request, 'professores/pesquisar.html', {
        'professores': professores,
        'nome': nome,
    })


def cadastrar(request):
    if request.method == 'POST':
        cpf = request.POST.get('cpf')
        matricula = request.POST.get('matricula')

        if professor.objects.filter(cpf=cpf).exists():
            return render(request, 'professores/cadastrar.html', {
                'erro': 'Este CPF já está cadastrado.'
            })

        if professor.objects.filter(matricula=matricula).exists():
            return render(request, 'professores/cadastrar.html', {
                'erro': 'Esta matrícula já está cadastrada.'
            })

        novo_professor = professor(
            cpf=cpf,
            matricula=matricula,
            nome=request.POST.get('nome'),
            idade=request.POST.get('idade') or None,
            email=request.POST.get('email'),
            telefone=request.POST.get('telefone'),
            endereco=request.POST.get('endereco')
        )
        novo_professor.save()
        return redirect('listar_professores')

    return render(request, 'professores/cadastrar.html')


