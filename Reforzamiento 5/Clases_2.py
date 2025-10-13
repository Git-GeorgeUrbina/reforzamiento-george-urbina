'''
2. Crear una clase llamada Circulo que contenga radio en su constructor y que contenga un
método área que devuelva el área de un círculo.
Adicionalmente habrá un método que devuelva el perímetro del círculo. También habrá un
método donde pedirá el radio del círculo.
Instanciar mínimo 2 veces la clase y mostrar resultados por consola.
'''

import math

class Circulo:
    def __init__(self, radio=0.0):
        self.radio = radio

    def dar_radio(self):
        self.radio = float(input("\nRadio del círculo: "))

    def area(self):
        return math.pi * (self.radio ** 2)

    def perimetro(self):
        return 2 * math.pi * self.radio

    def total_resultados(self):
        print("El circulo con radio {}, tiene un área de: {:.2f}".format(self.radio, self.area()))
        print("El circulo con radio {}, tiene un perímetro de: {:.2f}".format(self.radio, self.perimetro()))


circulo_1 = Circulo()
circulo_1.dar_radio()
circulo_1.total_resultados()

circulo_2 = Circulo()
circulo_2.dar_radio()
circulo_2.total_resultados()

