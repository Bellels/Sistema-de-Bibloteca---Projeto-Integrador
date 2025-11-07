class Aluno:
    def __init__(self, matricula_alu, nome_alu, senha_alu):
        self.matricula_alu = matricula_alu
        self.nome_alu = nome_alu
        self.senha_alu = senha_alu
        self.telefones_alu = []
        self.emails_alu = []

    def adicionar_telefone_alu(self, numero):
        self.telefones_alu.append(numero)

    def adicionar_email_alu(self, email_alu):
        self.emails_alu.append(email_alu)

    def __str__(self):
        return f"Aluno({self.matricula_alu}, {self.nome_alu}, Telefones={self.telefones_alu}, Emails={self.emails_alu})"
    