from django.urls import path
from . import views
urlpatterns = [
    path("cadastrar/", views.cadastrar, name="cadastrar_professor"),
    path("listar/", views.listar_professores, name="listar_professores"),
    path("pesquisar/", views.pesquisar, name="pesquisar_professores"),
]