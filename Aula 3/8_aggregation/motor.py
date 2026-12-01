class Motor:
    def __init__(self, marca, modelo, potencia):
        self.marca = marca
        self.modelo = modelo
        self.potencia = potencia

class Carro:
    def __init__(self):
        self.motores = []

    def adicionar_motor(self, motor):
        self.motores.append(motor)

    def listar_motors(self):
        for motor in self.motores:
            print(f'Marca: {motor.marca}, Modelo: {motor.modelo}, {motor.potencia} cv')

# Criado os motores OBJETOS
motor_v8 = Motor('Dodge', 'Ram 1500', 400)
motor_v6 = Motor('Ford', 'Mustang', 213)

# Criar o carro e add o motor
carro = Carro()
carro.adicionar_motor(motor_v8)
carro.adicionar_motor(motor_v6)

# Lista os motores
carro.listar_motors()