'''
8. Crear una clase Persona que contenga dos atributos: nombre y edad. Nombre y edad se ingresarán
por teclado en el constructor.
Declarar una segunda clase llamada Empleado que herede de la clase Persona y agregue un atributo sueldo.
Crearás un método que indicará si debe pagar impuestos (que sería el 10% de su sueldo y si sueldo es
superior a 4000 soles)
Instanciar la clase Empleado al menos para 3 empleados, mostrar el sueldo del empleado y cuánto debe pagar de impuesto.
'''

class Persona:
    def __init__(self):
        self.nombre = input("\nNombre: ")
        self.edad = int(input("Edad: "))

class Empleado(Persona):
    def __init__(self):
        super().__init__()
        self.sueldo = float(input("Sueldo: "))

    def evaluar_impuesto(self):
        if self.sueldo > 4000:
            impuesto = self.sueldo * 0.10
            print("\nEmpleado: {}".format(self.nombre))
            print("Sueldo: {:.2f}".format(self.sueldo))
            print("Impuesto del 10% a pagar: {:.2f}".format(impuesto))
        else:
            print("\nEmpleado: {}".format(self.nombre))
            print("Sueldo: {:.2f}".format(self.sueldo))
            print("No paga impuesto")


empleado_1 = Empleado()
empleado_1.evaluar_impuesto()

empleado_2 = Empleado()
empleado_2.evaluar_impuesto()

empleado_3 = Empleado()
empleado_3.evaluar_impuesto()



