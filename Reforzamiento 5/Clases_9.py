'''
9. Escribir una clase Figura que debe tener un atributo de nombre de la figura.
Habrá otra clase llamada Rectangulo que hereda de Figura. Pedirá una base y una altura en sus parámetros.
Tendrá un método que devuelva el área y perímetro de este rectángulo.
También habrá otra clase llamada Circulo que hereda también de Figura, pedirá por parámetro el radio y este
tendrá los métodos que calculará el área y otro método que calculará el perímetro del círculo
Realizar la instancia de la clase figura mínimo 4 veces para mostrar el uso en ambas figuras (2 casos para
ambas figuras) y resultados de todos los métodos mediante consola.
'''

import math

class Figura:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar_nombre(self):
        print(f"\n- {self.nombre}: ")

class Rectangulo(Figura):
    def __init__(self, base, altura):
        super().__init__("Rectángulo")
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

    def mostrar_resultados(self):
        self.mostrar_nombre()
        print(f"Base: {self.base}")
        print(f"Altura: {self.altura}")
        print(f"Área: {self.area():.2f}")
        print(f"Perímetro: {self.perimetro():.2f}")

class Circulo(Figura):
    def __init__(self, radio):
        super().__init__("Círculo")
        self.radio = radio

    def area(self):
        return math.pi * (self.radio ** 2)

    def perimetro(self):
        return 2 * math.pi * self.radio

    def mostrar_resultados(self):
        self.mostrar_nombre()
        print(f"Radio: {self.radio}")
        print(f"Área: {self.area():.2f}")
        print(f"Perímetro: {self.perimetro():.2f}")

print("\n--- Figuras ---")
rect_1 = Rectangulo(8, 3)
rect_2 = Rectangulo(14, 7)

circ_1 = Circulo(5)
circ_2 = Circulo(10.5)

figuras = [rect_1, rect_2, circ_1, circ_2]

for figura in figuras:
    figura.mostrar_resultados()
