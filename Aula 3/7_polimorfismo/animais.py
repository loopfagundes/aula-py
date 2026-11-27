class Cachorro:
    def som(self):
        print('au au')

class Gato:
    def som(self):
        print('maiu...')

animais = [Cachorro(), Gato()]

for animal in animais:
    animal.som()
