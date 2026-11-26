class Escola:
    def __init__(self, nome, idade, status=True):
        self.nome = nome
        self.idade = idade
        self.status = status

    def apresentar(self):
        print(f'O nome {self.nome} tem {self.idade} anos')

    def verificar_status(self):
        print(f'Status: {"ATIVO" if self.status else "INATIVO"}')


class Aluno(Escola):
    def __init__(self, nome, idade, ano, status=True):
        super().__init__(nome, idade, status)
        self.ano = ano

    def apresentar(self):
        super().apresentar()
        print(f'Sou aluno do {self.ano}º ano')


class Professor(Escola):
    def __init__(self, nome, idade, materia, status=True):
        super().__init__(nome, idade, status)
        self.materia = materia

    def apresentar(self):
        super().apresentar()
        print(f'Sou professor de {self.materia} da escola')


class Assistente(Escola):
    def __init__(self, nome, idade, bloco, status=True):
        super().__init__(nome, idade, status)
        self.bloco = bloco

    def apresentar(self):
        super().apresentar()
        print(f'Sou assistente do {self.bloco}')


a1 = Aluno(nome='João', idade=12, ano=8, status=True)
a1.apresentar()
a1.verificar_status()

p1 = Professor('Tatiane', 35, 'Língua Portuguesa')
p1.apresentar()
p1.verificar_status()

as1 = Assistente('Marcia', 25, 'Bloco 2', status=False)
as1.apresentar()
as1.verificar_status()
