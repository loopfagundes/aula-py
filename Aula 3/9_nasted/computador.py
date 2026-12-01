class Computador:
    def __init__(self, modelo, gpu_nome, gpu_memoria, cpu_nome, cpu_modelo):
        self.modelo = modelo
        self.gpu_nome = gpu_nome
        self.gpu = self.GPU(gpu_nome, gpu_memoria)
        self.cpu = self.CPU(cpu_nome, cpu_modelo)

    def mostrar_config(self):
        print(f'Computador: {self.modelo}')
        self.gpu.mostrar_gpu()
        self.cpu.mostrar_cpu()

    class GPU: # Class Nested
        def __init__(self, nome, memoria):
            self.nome = nome
            self.memoria = memoria

        def mostrar_gpu(self):
            print(f'GPU: {self.nome} e tem {self.memoria} GB')

    class CPU:
        def __init__(self, nome, modelo):
            self.nome = nome
            self.modelo = modelo

        def mostrar_cpu(self):
            print(f'CPU: {self.nome} e {self.modelo}')

pc1 = Computador('G1', 'Nvidia RTX 5070ti', '16', 'Intel', '12700k')
pc1.mostrar_config()