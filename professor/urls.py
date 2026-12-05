from django.urls import path
from . import views

urlpatterns = [
    path('cadastrar/', views.cadastrar_professor, name='cadastrar_professores'),
    path('listar/', views.listar_professores, name='listar_professores'),
    path('pesquisar/', views.pesquisar_professores, name='pesquisar_professores'),
    path('atualizar/<str:cpf>/', views.atualizar_professor, name='atualizar_professor'),
    path('excluir/<str:cpf>/', views.excluir_professor, name='excluir_professor'),
]