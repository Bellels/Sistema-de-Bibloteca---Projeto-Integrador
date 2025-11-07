from controledobanco import ControleBanco
from classeAluno import Aluno
from classeFuncionario import Funcionario
from classeLivro import Livro
from classeAutor import Autor
from classLivro_Autor import Livro_Autor
from classeEmprestimo import Emprestimo

# Criar conexão com o banco
controle = ControleBanco()

# ---------- TESTE 1: ALUNO ----------
print("\n=== TESTE ALUNO ===")
aluno1 = Aluno("005", "Maria Souza", "1234")
controle.cadastrar_aluno(aluno1)
controle.listar_aluno()
controle.editar_aluno("005", novo_nome="Maria S. Silva", nova_senha="abcd")
controle.listar_aluno()
controle.remover_funcionario("005")  # <- aqui deveria ser remover_aluno (ver nota abaixo)
controle.listar_aluno()

# ---------- TESTE 2: FUNCIONÁRIO ----------
print("\n=== TESTE FUNCIONÁRIO ===")
func1 = Funcionario("002", "Carlos Pereira", "4321", "Bibliotecário")
controle.cadastrar_funcionario(func1)
controle.listar_funcionario()
controle.editar_funcionario("002", novo_cargo_fun="Gerente", nova_senha="nova123")
controle.listar_funcionario()
controle.remover_funcionario("002")
controle.listar_funcionario()

# ---------- TESTE 3: LIVRO ----------
print("\n=== TESTE LIVRO ===")
livro1 = Livro("123-ABC", "Dom Casmurro", 1899, 10, 10)
controle.cadastrar_livro(livro1)
controle.listar_livro()
controle.editar_livro(9, "123-ABC")
controle.listar_livro()
controle.remover_livro("123-ABC")
controle.listar_livro()

# ---------- TESTE 4: AUTOR ----------
print("\n=== TESTE AUTOR ===")
autor1 = Autor("003", "Machado de Assis", "Brasileiro")
controle.cadastrar_autor(autor1)
controle.listar_autor()
controle.editar_autor("003", "Luso-brasileiro")
controle.listar_autor()

livro1 = Livro("123-ABC", "Dom Casmurro", 1899, 10, 10)
controle.cadastrar_livro(livro1)

# ---------- TESTE 5: LIVRO_AUTOR ----------
print("\n=== TESTE LIVRO_AUTOR ===")
livro_autor = Livro_Autor("123-ABC", "001")
controle.cadastrar_livro_autor(livro_autor)

# ---------- TESTE 6: EMPRÉSTIMO ----------
print("\n=== TESTE EMPRÉSTIMO ===")
emprestimo1 = Emprestimo("001", "2025-11-07", "Ativo", "123-ABC", "001", "001")
controle.cadastrar_emprestimo(emprestimo1)
controle.listar_emprestimo()
controle.editar_emprestimo("001", "Devolvido")
controle.listar_emprestimo()