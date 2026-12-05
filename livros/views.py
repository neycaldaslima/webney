from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .models import Livro



def listar_livros(request):
    livros = Livro.objects.all().order_by('titulo')
    return render(request, 'livros/listar.html', {'livros': livros})


def cadastrar(request):
    if request.method == 'POST':
        titulo = request.POST['titulo']
        autor = request.POST['autor']
        editora = request.POST.get('editora', '')
        ano_publicacao = request.POST['ano_publicacao']
        isbn = request.POST['isbn']
        if Livro.objects.filter(isbn=isbn).exists():
            return render(request, 'alunos/cadastrar_livros.html', {
                'erro': 'Este ISBN já está cadastrado.'
            })
        livro = Livro(
            titulo=titulo,
            autor=autor,
            editora=editora,
            ano_publicacao=ano_publicacao,
            isbn=isbn,
        )
        livro.save()
        messages.success(request, 'Livro cadastrado com sucesso.')
        return redirect('listar_livros')
    return render(request, 'alunos/cadastrar_livros.html')

def pesquisar(request):
    titulo = request.GET.get('titulo', '')
    livros = Livro.objects.filter(titulo__icontains=titulo)
    return render(request, 'livros/pesquisar.html', {
        'livros': livros,
        'titulo': titulo,
    })

def atualizar(request, isbn):
    livro = get_object_or_404(Livro, isbn=isbn)
    if request.method == 'POST':
        livro.titulo = request.POST['titulo']
        livro.autor = request.POST['autor']
        livro.ano_publicacao = request.POST['ano_publicacao']
        livro.save()
        return redirect('listar_livros')
    return render(request, 'livros/atualizar.html', {'livro': livro})

def excluir(request, isbn):
    livro = get_object_or_404(Livro, isbn=isbn)
    if request.method == 'POST':
        livro.delete()
        return redirect('listar_livros')
    return render(request, 'livros/excluir.html', {'livro': livro})


