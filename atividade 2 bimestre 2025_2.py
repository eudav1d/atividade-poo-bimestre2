class Transporte:
    def mover(self):
        print("O transporte está se movendo...")

# 2. Classes Filhas (Subclasses) 
class Carro(Transporte):
    def mover(self):
        print("O carro está rodando pela estrada.")

class Moto(Transporte):
    def mover(self):
        print("A moto está acelerando.")

class Bicicleta(Transporte):
    def mover(self):
        print("A bicicleta está pedalando.")


def main():
    # Criando a lista com objetos das três classes
    meus_veiculos = [
        Carro(),
        Moto(),
        Bicicleta(),
    ]

    print("--- Iniciando Simulação de Transporte ---\n")

    # 3. Percorrendo a lista e aplicando o Polimorfismo
    for veiculo in meus_veiculos:
           veiculo.mover()

if __name__ == "__main__":
    main()