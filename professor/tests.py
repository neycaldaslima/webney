from django.test import TestCase
from django.urls import reverse

from .models import Professor


class ProfessorViewsTests(TestCase):
    def test_all_professor_pages_link_to_main_menu(self):
        professor = Professor.objects.create(
            cpf='12345678901',
            matricula='PROF001',
            nome='Ana Silva',
            email='ana@example.com',
            telefone='11999999999',
            endereco='Rua A',
        )
        pages = (
            ('cadastrar_professores', []),
            ('listar_professores', []),
            ('pesquisar_professores', []),
            ('atualizar_professor', [professor.cpf]),
            ('excluir_professor', [professor.cpf]),
        )

        for route_name, args in pages:
            with self.subTest(page=route_name):
                response = self.client.get(reverse(route_name, args=args))

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'Voltar ao menu principal')
                self.assertContains(response, reverse('cadastrar_alunos'))
                self.assertContains(response, 'back-to-menu')

    def test_empty_professor_list_has_styled_actions(self):
        response = self.client.get(reverse('listar_professores'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'class="data-table"')
        self.assertContains(response, 'class="empty-state"')
        self.assertContains(response, 'class="page-actions"')
        self.assertContains(response, 'class="action-button"')

    def test_list_page_shows_professor_details_in_table(self):
        Professor.objects.create(
            cpf='12345678901',
            matricula='PROF001',
            nome='Ana Silva',
            idade=35,
            email='ana@example.com',
            telefone='11999999999',
            endereco='Rua A',
        )

        response = self.client.get(reverse('listar_professores'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'class="data-table"')
        self.assertContains(response, 'Ana Silva')
        self.assertContains(response, 'ana@example.com')

    def test_registration_creates_professor(self):
        response = self.client.post(
            reverse('cadastrar_professores'),
            {
                'cpf': '12345678901',
                'matricula': 'PROF001',
                'nome': 'Ana Silva',
                'idade': '35',
                'email': 'ana@example.com',
                'telefone': '11999999999',
                'endereco': 'Rua A',
            },
            follow=True,
        )

        self.assertRedirects(response, reverse('listar_professores'))
        self.assertTrue(Professor.objects.filter(cpf='12345678901').exists())
        self.assertContains(response, 'Professor cadastrado com sucesso.')
        self.assertContains(response, 'Ana Silva')

    def test_search_filters_by_name(self):
        Professor.objects.create(
            cpf='12345678901',
            matricula='PROF001',
            nome='Ana Silva',
            email='ana@example.com',
            telefone='11999999999',
            endereco='Rua A',
        )

        response = self.client.get(
            reverse('pesquisar_professores'),
            {'nome': 'silva'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'class="data-table"')
        self.assertContains(response, '12345678901')
        self.assertContains(response, 'ana@example.com')
        self.assertContains(response, 'Ana Silva')

    def test_delete_requires_post_confirmation(self):
        professor = Professor.objects.create(
            cpf='12345678901',
            matricula='PROF001',
            nome='Ana Silva',
            email='ana@example.com',
            telefone='11999999999',
            endereco='Rua A',
        )

        response = self.client.get(
            reverse('excluir_professor', args=[professor.cpf]),
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Professor.objects.filter(cpf=professor.cpf).exists())

        response = self.client.post(
            reverse('excluir_professor', args=[professor.cpf]),
        )
        self.assertRedirects(response, reverse('pesquisar_professores'))
        self.assertFalse(Professor.objects.filter(cpf=professor.cpf).exists())
