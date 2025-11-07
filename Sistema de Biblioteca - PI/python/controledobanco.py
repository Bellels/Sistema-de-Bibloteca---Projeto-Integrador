from classeAluno import Aluno
from classeFuncionario import Funcionario
from classeLivro import Livro
from classeAutor import Autor
from classLivro_Autor import Livro_Autor
from classeEmprestimo import Emprestimo

import psycopg2
from psycopg2 import OperationalError

#Conectar e controlar o acesso ao banco de dados 
class ControleBanco:
    def __init__(self):
        try:
            self.conexao = psycopg2.connect(
                user="postgres",
                password="234871",
                host="localhost",
                port="5432",
                database="SistemadeBibliotecaPI"
            )
            self.cursor = self.conexao.cursor()
            print("Conexão bem-sucedida com o PostgreSQL!")
        except OperationalError as erro:
            print("Erro ao conectar com o PostgreSQL:")
            print(erro)
            self.conexao = None
            self.cursor = None

#                                              -----CRUD ALUBO-----
#CADASTRAR ALUNO
    def cadastrar_aluno(self, aluno: Aluno):
        sql = """INSERT INTO Aluno (matricula_alu, nome_alu, senha_alu) VALUES (%s, %s, %s)"""
        valores = (aluno.matricula_alu, aluno.nome_alu, aluno.senha_alu)
        self.cursor.execute(sql, valores)

        #Inserir telefone do aluno
        sql_telefone_alu = """INSERT INTO Telefone_aluno (matricula_alu, telefone) VALUES (%s, %s)"""
        for telefone in aluno.telefones_alu:
            valores_telefone = (aluno.matricula_alu, telefone)
            self.cursor.execute(sql_telefone_alu, valores_telefone)

        #Inserir e-mail do aluno
        sql_email_alu = """INSERT INTO Email_aluno (matricula_alu, email) VALUES (%s,%s)"""
        for email in aluno.emails_alu:
            valores_email = (aluno.matricula_alu, email)
            self.cursor.execute(sql_email_alu, valores_email)    
        
        self.conexao.commit()
        print('Aluno inserido com sucesso!') 

#LISTAR ALUNO
    def listar_aluno(self):
        sql = "SELECT matricula_alu, nome_alu FROM Aluno;"
        self.cursor.execute(sql)
        alunos = self.cursor.fetchall()
        for aluno in alunos:
            print(aluno)
        return alunos

#ATUALIZAR/EDITAR ALUNO
    def editar_aluno(self, matricula_alu, novo_nome=None, nova_senha=None):
        if novo_nome and nova_senha:
            sql = "UPDATE Aluno SET nome_alu = %s, senha_alu = %s WHERE matricula_alu = %s"
            self.cursor.execute(sql, (novo_nome, nova_senha, matricula_alu))
        elif novo_nome:
            sql = "UPDATE Aluno SET nome_alu = %s WHERE matricula_alu = %s"
            self.cursor.execute(sql, (novo_nome, matricula_alu))
        elif nova_senha:
            sql = "UPDATE Aluno SET senha_alu = %s WHERE matricula_alu = %s"
            self.cursor.execute(sql, (nova_senha, matricula_alu))
        else:
            print("Nenhum dado para atualização fornecido.")
            return
            
        self.conexao.commit()
        print(f'Aluno {matricula_alu} atualizado com sucesso!')

#DELETAR ALUNO
    def remover_aluno(self, matricula_alu):
        sql = "DELETE FROM Aluno WHERE matricula_alu = %s"
        self.cursor.execute(sql, (matricula_alu,))
        self.conexao.commit()
        print('Aluno removido com sucesso!')

#                                                -----||-----

#                                         -----CRUD FUNCIONÁRIO-----
#CADASTRAR FUNCIONÁRO
    def cadastrar_funcionario(self, funcionario: Funcionario):
        sql = """INSERT INTO Funcionario (matricula_fun, nome_fun, senha_fun, cargo_fun) VALUES (%s, %s, %s, %s)"""
        valores = (funcionario.matricula_fun, funcionario.nome_fun, funcionario.senha_fun, funcionario.cargo_fun)
        self.cursor.execute(sql, valores)

        #Inserir e-mail do aluno
        sql_email_fun = """INSERT INTO Email_fun (matricula_fun, email) VALUES (%s,%s)"""
        for email in funcionario.emails_fun:
            valores_email = (funcionario.matricula_fun, email)
            self.cursor.execute(sql_email_fun, valores_email)    
        
        self.conexao.commit()
        print('Funcionário inserido com sucesso!') 

#LISTAR FUNCIONÁRIO
    def listar_funcionario(self):
        sql = "SELECT matricula_fun, nome_fun, cargo_fun FROM Funcionario;"
        self.cursor.execute(sql)
        funcionarios = self.cursor.fetchall()
        for funcionario in funcionarios:
            print(funcionario)
        return funcionarios

#ATUALIZAR/EDITAR FUNCIONÁRIO
    def editar_funcionario(self, matricula_fun, novo_cargo_fun=None, nova_senha=None):
        if novo_cargo_fun and nova_senha:
            sql = "UPDATE Funcionario SET cargo_fun = %s, senha_fun = %s WHERE matricula_fun = %s"
            self.cursor.execute(sql, (novo_cargo_fun, nova_senha, matricula_fun))
        elif novo_cargo_fun:
            sql = "UPDATE Funcionario SET cargo_fun = %s WHERE matricula_fun = %s"
            self.cursor.execute(sql, (novo_cargo_fun, matricula_fun))
        elif nova_senha:
            sql = "UPDATE Funcionario SET senha_fun = %s WHERE matricula_fun = %s"
            self.cursor.execute(sql, (nova_senha, matricula_fun))
        else:
            print("Nenhum dado para atualização fornecido.")
            return
            
        self.conexao.commit()
        print(f'Funcionário {matricula_fun} atualizado com sucesso!')

#DELETAR FUNCIONÁRIO
    def remover_funcionario(self, matricula_fun):
        sql = "DELETE FROM Funcionario WHERE matricula_fun = %s"
        self.cursor.execute(sql, (matricula_fun,))
        self.conexao.commit()
        print('Funcionário removido com sucesso!')  

#                                                -----||-----

#                                               -----CRUD LIVRO-----
#CADASTRAR LIVRO
    def cadastrar_livro(self, livro: Livro):
        sql = """INSERT INTO Livro (isbn, titulo, ano_publi, exemplares_tot, exemplares_dispo) VALUES (%s, %s, %s, %s, %s)"""
        valores = (livro.isbn, livro.titulo, livro.ano_publi, livro.exemplares_tot, livro.exemplares_dispo)
        self.cursor.execute(sql, valores)
        self.conexao.commit()
        print('Livro inserido com sucesso!') 

#LISTAR LIVRO
    def listar_livro(self):
        sql = "SELECT isbn, titulo, ano_publi, exemplares_tot, exemplares_dispo FROM Livro;" #Se possível adicionar WHERE
        self.cursor.execute(sql)
        livros = self.cursor.fetchall()
        for livro in livros:
            print(livro)
        return livros

#ATUALIZAR/EDITAR LIVRO
    def editar_livro(self, exemplares_dispo, isbn):
        sql = "UPDATE livro SET exemplares_dispo = %s WHERE isbn = %s"
        self.cursor.execute(sql, (exemplares_dispo, isbn))
        self.conexao.commit()
        print('Quantidade de livros atualizado!')
    
#DELETAR LIVRO
    def remover_livro(self, isbn):
        sql = "DELETE FROM livro WHERE isbn = %s"
        self.cursor.execute(sql, (isbn,))
        self.conexao.commit()
        print('Livro removido com sucesso!')

#                                                -----||-----

#                                               -----AUTOR-----
#CADASTRAR AUTOR
    def cadastrar_autor(self, autor: Autor):
        sql = """INSERT INTO Autor (cod_aut, nome_autor, nacionalidade) VALUES (%s, %s, %s)"""
        valores = (autor.cod_aut, autor.nome_aut, autor.nacionalidade)
        self.cursor.execute(sql, valores)
        self.conexao.commit()
        print('Autor inserido com sucesso!') 

#LISTAR AUTOR
    def listar_autor(self):
            sql = "SELECT cod_aut, nome_autor, nacionalidade FROM Autor;" #Se possível adicionar WHERE
            self.cursor.execute(sql)
            autores = self.cursor.fetchall()
            for autor in autores:
                print(autor)
            return autores

#ATUALIZAR/EDITAR AUTOR
    def editar_autor(self, cod_aut, nacionalidade):
        sql = "UPDATE Autor SET nacionalidade = %s WHERE cod_aut = %s"
        self.cursor.execute(sql, (nacionalidade, cod_aut))
        self.conexao.commit()
        print('Nacionalidade atualizada!')

#                                                -----||-----

#                                               -----LIVRO_AUTOR-----
#CADASTRAR LIVRO_AUTOR
    def cadastrar_livro_autor(self, livro_autor: Livro_Autor):
        sql = """INSERT INTO Livro_autor (isbn, cod_aut) VALUES (%s, %s)"""
        valores = (livro_autor.isbn, livro_autor.cod_aut)
        self.cursor.execute(sql, valores)
        self.conexao.commit()
        print('Livro/Autor inserido com sucesso!') 
        
#                                                -----||-----

#                                               -----EMPRÉSTMO-----
#CADASTRAR EMPRÉSTIMO
    def cadastrar_emprestimo(self, emprestimo: Emprestimo):
        sql = """INSERT INTO Emprestimo (cod_empres, data_empres, status, isbn, matricula_alu, matricula_fun) VALUES (%s, %s, %s, %s, %s, %s)"""
        valores = (emprestimo.cod_empres, emprestimo.data_empres, emprestimo.status, emprestimo.isbn, emprestimo.matricula_alu, emprestimo.matricula_fun)
        self.cursor.execute(sql, valores)
        self.conexao.commit()
        print('Empréstimo inserido com sucesso!') 

#LISTAR EMPRÉSTIMO
    def listar_emprestimo(self):
            sql = "SELECT cod_empres, data_empres, status, isbn, matricula_alu, matricula_fun FROM Emprestimo;" #Se possível adicionar WHERE
            self.cursor.execute(sql)
            emprestimos = self.cursor.fetchall()
            for emprestimo in emprestimos:
                print(emprestimo)
            return emprestimos

#ATUALIZAR/EDITAR EMPRÉSTIMO
    def editar_emprestimo(self, cod_empres, status):
        sql = "UPDATE Emprestimo SET status = %s WHERE cod_empres = %s"
        self.cursor.execute(sql, (status, cod_empres))
        self.conexao.commit()
        print('Status atualizado!')



    