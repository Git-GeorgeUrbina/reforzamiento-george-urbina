'''
5. Crear una clase Persona con los siguientes requerimientos.
La clase tendrá como atributos el nombre, edad y sueldo de una persona. Implementar los métodos
necesarios para inicializar los atributos (constructor), un método para mostrar los datos e indicar
si la persona es mayor de edad o no y otro método que bonificación que retornará el 20% adicional de
su sueldo, en caso sea mayor de edad. Un método para saber cuántos meses ha estado trabajando en la empresa
Instanciar por lo menos la clase con 3 diferentes personas.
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


persona_1 = Persona("Juana", 32, 4000)
persona_2 = Persona("Luisa", 25, 3800)
persona_3 = Persona("Pedro", 29, 3500)

persona_1.indicar_meses_trabajo(48)
persona_2.indicar_meses_trabajo(24)
persona_3.indicar_meses_trabajo(8)

personas = [persona_1, persona_2, persona_3]

for persona in personas:
    persona.mostrar_datos()
    persona.total_sueldo_bonificacion()
    persona.tiempo_trabajo()