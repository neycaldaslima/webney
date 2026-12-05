from django.test import TestCase
from django.urls import reverse

from .models import Aluno
from livros.models import Livro


class CadastrarAlunoTests(TestCase):
    def test_book_registration_page_has_link_to_main_menu(self):
        response = self.client.get(reverse('cadastrar_livros'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Voltar ao menu principal')
        self.assertContains(response, reverse('cadastrar_alunos'))
        self.assertContains(response, 'back-to-menu')

    def test_registration_page_has_professor_and_book_navigation(self):
        Livro.objects.create(
            titulo='Dom Casmurro',
            autor='Machado de Assis',
            ano_publicacao=1899,
            isbn='9781234567890',
        )

        response = self.client.get(reverse('cadastrar_alunos'))

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'Selecione um livro')
        self.assertNotContains(response, 'Nenhum livro cadastrado')
        self.assertContains(response, reverse('listar_livros'))
        self.assertContains(response, reverse('pesquisar_livros'))
        self.assertContains(response, reverse('cadastrar_professores'))
        self.assertContains(response, reverse('listar_professores'))
        self.assertContains(response, reverse('pesquisar_professores'))

    def test_student_registration_does_not_require_a_book(self):
        response = self.client.post(
            reverse('cadastrar_alunos'),
            {
                'cpf': '10987654321',
                'matricula': '2026002',
                'nome': 'Bruno Lima',
                'idade': '',
                'email': 'bruno@example.com',
                'telefone': '11888888888',
                'endereco': 'Rua B',
            },
        )

        self.assertRedirects(response, reverse('listar_alunos'))
        self.assertTrue(Aluno.objects.filter(cpf='10987654321').exists())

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


class CadastrarLivroTests(TestCase):
    def test_list_page_shows_books(self):
        Livro.objects.create(
            titulo='Dom Casmurro',
            autor='Machado de Assis',
            ano_publicacao=1899,
            isbn='9781234567890',
        )

        response = self.client.get(reverse('listar_livros'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<table class="data-table">')
        self.assertContains(response, 'Dom Casmurro')
        self.assertContains(response, 'Machado de Assis')
        self.assertContains(response, 'back-to-menu')

    def test_search_filters_by_title(self):
        Livro.objects.create(
            titulo='Dom Casmurro',
            autor='Machado de Assis',
            ano_publicacao=1899,
            isbn='9781234567890',
        )
        Livro.objects.create(
            titulo='O Cortiço',
            autor='Aluísio Azevedo',
            ano_publicacao=1890,
            isbn='9780987654321',
        )

        response = self.client.get(
            reverse('pesquisar_livros'),
            {'titulo': 'cortiço'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'O Cortiço')
        self.assertNotContains(response, 'Dom Casmurro')
        self.assertContains(response, 'class="back-to-menu"')

    def test_book_registration_saves_book_fields(self):
        response = self.client.post(
            reverse('cadastrar_livros'),
            {
                'titulo': 'O Cortiço',
                'autor': 'Aluísio Azevedo',
                'editora': 'Editora A',
                'ano_publicacao': '1890',
                'isbn': '9780987654321',
            },
        )

        self.assertRedirects(response, reverse('listar_livros'))
        livro = Livro.objects.get(isbn='9780987654321')
        self.assertEqual(livro.titulo, 'O Cortiço')
        self.assertEqual(livro.editora, 'Editora A')

        list_response = self.client.get(reverse('listar_livros'))
        self.assertContains(list_response, 'O Cortiço')

    def test_book_registration_rejects_duplicate_isbn(self):
        Livro.objects.create(
            titulo='Dom Casmurro',
            autor='Machado de Assis',
            ano_publicacao=1899,
            isbn='9781234567890',
        )

        response = self.client.post(
            reverse('cadastrar_livros'),
            {
                'titulo': 'Outro livro',
                'autor': 'Outro autor',
                'editora': '',
                'ano_publicacao': '2020',
                'isbn': '9781234567890',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Este ISBN já está cadastrado.')
        self.assertEqual(Livro.objects.count(), 1)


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
        self.assertContains(response, 'Voltar')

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

    def test_delete_missing_aluno_redirects_with_message(self):
        response = self.client.post(
            reverse('excluir_aluno', args=['72801577015']),
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Aluno não encontrado ou já excluído.')
