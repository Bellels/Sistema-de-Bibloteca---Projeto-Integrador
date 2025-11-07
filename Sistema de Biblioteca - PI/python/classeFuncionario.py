class Funcionario:
    def __init__(self, matricula_fun, nome_fun, senha_fun, cargo_fun):
        self.matricula_fun = matricula_fun
        self.nome_fun = nome_fun
        self.senha_fun = senha_fun
        self.cargo_fun = cargo_fun
        self.emails_fun = []

    def adicionar_email(self, email_fun):
        self.emails_fun.append(email_fun)

    def __str__(self):
        return f"Funconario({self.matricula_fun}, {self.nome_fun}, Emails={self.emails_fun})"