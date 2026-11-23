class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f'{self.nome} tem {self.idade} anos.')

class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo):
        super().__init__(nome, idade)
        self.cargo = cargo

    def trabalhar(self):
        print(f'{self.nome} está trabalhando como {self.cargo}')

class Cliente(Pessoa):
    def __init__(self, nome, idade, projeto):
        super().__init__(nome, idade)
        self.projeto = projeto

    def trabalha_projeto(self):
        print(f'{self.nome} está projeto como {self.projeto}')

f1 = Funcionario('Fernando', '30', 'DevOps')
f1.apresentar()
f1.trabalhar()

c1 = Cliente('João', 40, 'Clouds')
c1.apresentar()
c1.trabalha_projeto()