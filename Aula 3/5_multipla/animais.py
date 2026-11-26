# Class avo

class Animal:
    def __init__(self, nome):
        self.nome = nome

# Class pai
class Predador(Animal):
    def cacando(self):
        print(f'Este animal {self.nome} está caçando!')

class Presa(Animal):
    def fugindo(self):
        print(f'Este animal {self.nome} está sendo caçando!')

# Class Filho
class Coelho(Presa):
    pass

class Tigre(Predador):
    pass

# multi
class Lobo(Predador, Presa):
    pass

c1 = Coelho('Coelho')
t1 = Tigre('Tigre')
l1 = Lobo('Lobo')

c1.fugindo()
t1.cacando()
l1.cacando()