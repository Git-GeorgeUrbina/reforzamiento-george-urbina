'''
10. Crear una clase llamada Soldado para un juego sobre un mapa la cual deberá tener como atributos
en el constructor posición X y posición Y las cuales iniciarán en 0, agregar un nombre a este soldado
dentro de estos atributos.
La clase debe tener los siguientes métodos. Caminar hacia el eje X en donde se indicará cuántos pasos
dará y otra clase que le permitirá caminar por el eje Y, en caso se indique un número negativo indicar
que solo puede llegar hasta el 0 si es menor a los pasos ya dados.
Crear finalmente un método adicional que irá guardando los pasos que ha dado dentro de una lista para
que finalmente al usar este método me muestre el historial de movimientos del Soldado, tanto en el eje X y en eje Y
Instanciar un mínimo de 5 movimientos para que muestre finalmente el historial de pasos de tu soldado
'''

class Soldado:
    def __init__(self, nombre):
        self.nombre = nombre
        self.pos_x = 0
        self.pos_y = 0
        self.historial = []

    def mover_x(self, pasos):
        if pasos < 0:
            nueva_pos = max(0, self.pos_x + pasos)
        else:
            nueva_pos = self.pos_x + pasos

        self.historial.append(f"Movimiento en X: de {self.pos_x} -> {nueva_pos}")
        self.pos_x = nueva_pos

    def mover_y(self, pasos):
        if pasos < 0:
            nueva_pos = max(0, self.pos_y + pasos)
        else:
            nueva_pos = self.pos_y + pasos

        self.historial.append(f"Movimiento en Y: de {self.pos_y} -> {nueva_pos}")
        self.pos_y = nueva_pos

    def mostrar_posicion(self):
        print(f"\nPosición actual de {self.nombre}: (X={self.pos_x}, Y={self.pos_y})")

    def mostrar_historial(self):
        print(f"\nHistorial de movimientos de {self.nombre}")
        for movimiento in self.historial:
            print(movimiento)
        print(f"Posición final → (X={self.pos_x}, Y={self.pos_y})")


soldado_1 = Soldado("General del Aire")
soldado_1.mostrar_posicion()

soldado_1.mover_x(7)
soldado_1.mover_y(3)
soldado_1.mover_x(-1)
soldado_1.mover_y(4)
soldado_1.mover_y(-3)

soldado_1.mostrar_historial()