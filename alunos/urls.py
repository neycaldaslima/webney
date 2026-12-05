from django.urls import path
from . import views
from livros.views import (
    cadastrar as cadastrar_livro,
    listar_livros,
    pesquisar as pesquisar_livros,
)

urlpatterns = [
    path("", views.listar_alunos, name="home"),
    path("cadastrar/", views.cadastrar, name="cadastrar_alunos"),
    path("listar/", views.listar_alunos, name="listar_alunos"),
    path("pesquisar/", views.pesquisar, name="pesquisar_alunos"),
    path("atualizar/<str:cpf>/", views.atualizar, name='atualizar'),
    path("excluir/<str:cpf>/", views.excluir, name='excluir_aluno'),
    

    path('cadastrar_livros/', cadastrar_livro, name='cadastrar_livros'),
    path('listar_livros/', listar_livros, name='listar_livros'),
    path('pesquisar_livros/', pesquisar_livros, name='pesquisar_livros'),
]
    
