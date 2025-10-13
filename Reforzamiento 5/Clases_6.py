'''
6. Crear una clase PersonaPrestamo que hereda de la clase anterior (problema 5) donde tendrá
los métodos: Uno, que indicará si la persona está apta para un préstamo solo si ha estado más
de 12 meses trabajando en la empresa en caso contrario se le informa que no es posible darle
el préstamo y la otra condición adicional es si su edad es mayor de 25 años.
Agregar un segundo método a esta nueva clase que te indicará si estás aprobado recibirás 10 veces
tu sueldo de préstamo, el total de préstamo otorgado es {cantidad_prestamo}.
Instanciar 3 veces la clase para mostrar diferentes resultados.
'''

class Persona:

    def __init__(self, nombre, edad, sueldo):
        self.nombre = nombre
        self.edad = edad
        self.sueldo = sueldo
        self.meses_trabajo = 0

    def mostrar_datos(self):
        print("\nNombre: {}".format(self.nombre))
        print("Edad: {} años".format(self.edad))
        print("Sueldo: {:.2f}".format(self.sueldo))
        print("Meses laborados: {}".format(self.meses_trabajo))

        if self.es_mayor_edad():
            print("Es mayor de edad")
        else:
            print("No es mayor de edad")

    def es_mayor_edad(self):
        return self.edad >= 18

    def bonificacion(self):
        if self.es_mayor_edad():
            return self.sueldo * 0.20
        else:
            return 0

    def total_sueldo_bonificacion(self):
        total = self.sueldo + self.bonificacion()
        print("Bonificación: {:.2f}".format(self.bonificacion()))
        print("Total recibido (sueldo + bonificación): {:.2f}".format(total))

    def tiempo_trabajo(self):
        print("El Sr(a). {} ha laborado {} meses".format(self.nombre, self.meses_trabajo))

    def indicar_meses_trabajo(self, meses):
        self.meses_trabajo = meses


class PersonaPrestamo(Persona):

    def evaluacion_apto_prestamo(self):
        if self.meses_trabajo > 12 and self.edad > 25:
            print("\n {} es apto(a) para un préstamo".format(self.nombre))
            return True
        else:
            print("\n{} no es apto para el préstamo, por motivo de: ".format(self.nombre))
            if self.meses_trabajo <= 12:
                print("No tiene más de 12 meses trabajando")
            if self.edad <= 25:
                print("No tiene mas de 25 años de edad")
            return False

    def prestamo_entregado(self):
        if self.evaluacion_apto_prestamo():
            cantidad_prestamo = self.sueldo * 10
            print("\nPor tanto, el Total de préstamo a entregar es: {:.2f}".format(cantidad_prestamo))
        else:
            print("\nPor tanto, No se entrega préstamo")


persona_1 = PersonaPrestamo("Julia", 40, 5000)
persona_1.indicar_meses_trabajo(18)

persona_2 = PersonaPrestamo("Maria", 35, 4000)
persona_2.indicar_meses_trabajo(11)

persona_3 = PersonaPrestamo("Pedro", 24, 3000)
persona_3.indicar_meses_trabajo(8)

personas = [persona_1, persona_2, persona_3]

for persona in personas:
    persona.mostrar_datos()
    persona.prestamo_entregado()