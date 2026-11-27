class Personagens():
    def falar(self):
        print('Eu sou um Personagem')

class Guerreiro(Personagens):
    def falar(self):
        print('Eu sou um Guerreiro forte')

class Mago(Personagens):
    def falar(self):
        print('Eu sou um Mago mais sábio e elementos')

class Arqueiro(Personagens):
    def falar(self):
        print('Eu sou um Arqueiro rapido e com falção')

personagens = [Guerreiro(), Mago(), Arqueiro()]

for personagem in personagens:
    personagem.falar()

