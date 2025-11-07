CREATE TABLE Aluno(
    matricula_alu INT, 
    nome_alu VARCHAR(150),
    senha_alu VARCHAR(8),
    PRIMARY KEY (matricula_alu)
);

CREATE TABLE Telefone_alu(
    matricula_alu INT,
    numero VARCHAR(15),
    PRIMARY KEY (matricula_alu, numero),
    FOREIGN KEY (matricula_alu) REFERENCES Aluno(matricula_alu)
);

CREATE TABLE Email_alu(
    matricula_alu INT,
    email_alu VARCHAR(150),
    PRIMARY KEY (matricula_alu, email_alu),
    FOREIGN KEY (matricula_alu) REFERENCES Aluno(matricula_alu)
);

CREATE TABLE Funcionario(
    matricula_fun INT, 
    nome_fun VARCHAR(150),
    senha_fun VARCHAR(8),
    cargo_fun VARCHAR(50),
    PRIMARY KEY (matricula_fun)
);

CREATE TABLE Email_fun(
    matricula_fun INT,
    email_fun VARCHAR(150),
    PRIMARY KEY (matricula_fun, email_fun),
    FOREIGN KEY (matricula_fun) REFERENCES Funcionario(matricula_fun)
);

CREATE TABLE Livro(
    isbn VARCHAR(17),
    titulo VARCHAR(150),
    ano_publi INT,
    exemplares_tot INT, 
    exemplares_dispo INT, 
    PRIMARY KEY (isbn)
);

CREATE TABLE Emprestimo(
    cod_empres INT,
    data_empres DATE,
    status VARCHAR(100),
    isbn VARCHAR(17),
    matricula_alu INT,
    matricula_fun INT,
    PRIMARY KEY (cod_empres),
    FOREIGN KEY (isbn) REFERENCES Livro(isbn),
    FOREIGN KEY (matricula_alu) REFERENCES Aluno(matricula_alu),
    FOREIGN KEY (matricula_fun) REFERENCES Funcionario(matricula_fun)
);

CREATE TABLE Autor(
    cod_aut INT, 
    nome_autor VARCHAR(150),
    nacionalidade VARCHAR(100),
    PRIMARY KEY (cod_aut)
);

CREATE TABLE Livro_autor(
    isbn VARCHAR(17),
    cod_aut INT,
    PRIMARY KEY (isbn, cod_aut),
    FOREIGN KEY (isbn) REFERENCES Livro(isbn),
    FOREIGN KEY (cod_aut) REFERENCES Autor(cod_aut)
)