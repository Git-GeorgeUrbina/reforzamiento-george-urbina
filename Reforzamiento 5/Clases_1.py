'''
1. Crear una clase Empleado que contenga los siguientes métodos, uno que pida ingresar
un nombre, apellido y edad, un método para pedir su sueldo actual y otro método que lo
imprima ambos resultados, pero estarán contenidos en un diccionario. Comprobar los métodos
instanciado la clase respectivamente al menos para 3 empleados. Considerar en el constructor
los valores necesarios.
'''

class Empleado:
    def __init__(self):
        self.nombre = ""
        self.apellido = ""
        self.edad = 0
        self.sueldo = 0.0

    def describir_info(self):
        self.nombre = input("\nIngrese nombre: ")
        self.apellido = input("Ingrese apellido: ")
        self.edad = int(input("Ingrese edad: "))

    def describir_sueldo(self):
        self.sueldo = float(input("Ingrese el sueldo: "))

    def total_resultado(self):
        info = {"Nombre": self.nombre, "Apellido": self.apellido, "Edad": self.edad, "Sueldo": self.sueldo}
        print(info)


empleado_1 = Empleado()
empleado_1.describir_info()
empleado_1.describir_sueldo()
empleado_1.total_resultado()

empleado_2 = Empleado()
empleado_2.describir_info()
empleado_2.describir_sueldo()
empleado_2.total_resultado()

empleado_3 = Empleado()
empleado_3.describir_info()
empleado_3.describir_sueldo()
empleado_3.total_resultado()