from django.test import TestCase
from django.urls import reverse

from .models import Aluno


class CadastrarAlunoTests(TestCase):
    def test_duplicate_matricula_shows_error_without_saving(self):
        Aluno.objects.create(
            cpf='12345678901',
            matricula='2026001',
            nome='Ana Silva',
            idade=20,
            email='ana@example.com',
            telefone='11999999999',
            endereco='Rua A',
        )

        response = self.client.post(
            reverse('cadastrar_alunos'),
            {
                'cpf': '10987654321',
                'matricula': '2026001',
                'nome': 'Bruno Lima',
                'idade': '',
                'email': 'bruno@example.com',
                'telefone': '11888888888',
                'endereco': 'Rua B',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Esta matrícula já está cadastrada.')
        self.assertEqual(Aluno.objects.count(), 1)


class PesquisarAtualizarAlunoTests(TestCase):
    def setUp(self):
        self.aluno = Aluno.objects.create(
            cpf='12345678901',
            matricula='2026001',
            nome='Ana Silva',
            idade=20,
            email='ana@example.com',
            telefone='11999999999',
            endereco='Rua A',
        )

    def test_search_filters_by_partial_name(self):
        response = self.client.get(
            reverse('pesquisar_alunos'),
            {'nome': 'silva'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ana Silva')

    def test_update_uses_cpf_as_primary_key(self):
        response = self.client.post(
            reverse('atualizar', args=[self.aluno.cpf]),
            {
                'matricula': '2026001',
                'nome': 'Ana Souza',
                'idade': '21',
                'email': 'ana.souza@example.com',
                'telefone': '11999999999',
                'endereco': 'Rua B',
            },
        )

        self.assertRedirects(response, reverse('pesquisar_alunos'))
        self.aluno.refresh_from_db()
        self.assertEqual(self.aluno.nome, 'Ana Souza')
        self.assertEqual(self.aluno.endereco, 'Rua B')

    def test_delete_confirmation_removes_aluno(self):
        response = self.client.post(
            reverse('excluir_aluno', args=[self.aluno.cpf]),
        )

        self.assertRedirects(response, reverse('pesquisar_alunos'))
        self.assertFalse(Aluno.objects.filter(cpf=self.aluno.cpf).exists())

    def test_delete_confirmation_page_keeps_aluno_until_confirmed(self):
        response = self.client.get(
            reverse('excluir_aluno', args=[self.aluno.cpf]),
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Confirmar exclusão')
        self.assertTrue(Aluno.objects.filter(cpf=self.aluno.cpf).exists())
