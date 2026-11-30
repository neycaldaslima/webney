from django.urls import path
from . import views
urlpatterns = [
    path("cadastrar/", views.cadastrar, name="cadastrar_alunos"),
    path("listar/", views.listar_alunos, name="listar_alunos"),
    path("pesquisar/", views.pesquisar, name="pesquisar_alunos"),
    path("atualizar/<str:cpf>/", views.atualizar, name='atualizar'),
    path("excluir/<str:cpf>/", views.excluir, name='excluir_aluno'),
    
]