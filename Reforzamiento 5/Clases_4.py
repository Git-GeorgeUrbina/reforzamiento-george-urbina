'''
4. Crear una clase Alumno que tenga como atributos el nombre, edad y la nota final del alumno.
Crear los métodos para inicializar sus atributos, otro para imprimirlos y un método para mostrar
un mensaje con el resultado de la nota, si ha aprobado (mayor o igual a 13) o no el alumno.
Instanciar la clase por lo menos 4 veces (4 alumnos)
'''

class Alumno:
    def __init__(self):
        self.nombre = ""
        self.edad = 0
        self.nota_final = 0.0

    def anotar_datos(self):
        self.nombre = input("\nIngrese nombre: ")
        self.edad = int(input("Ingrese edad: "))
        self.nota_final = float(input("Ingrese la nota: "))

    def imprimir_datos(self):
        print("\nAlumno: {}".format(self.nombre))
        print("Edad: {}".format(self.edad))
        print("Nota: {}".format(self.nota_final))

    def total_resultado(self):
        if self.nota_final >= 13:
            print("Alumno aprobado")
        else:
            print("Alumno desaprobado")


alumno_1 = Alumno()
alumno_1.anotar_datos()
alumno_1.imprimir_datos()
alumno_1.total_resultado()

alumno_2 = Alumno()
alumno_2.anotar_datos()
alumno_2.imprimir_datos()
alumno_2.total_resultado()

alumno_3 = Alumno()
alumno_3.anotar_datos()
alumno_3.imprimir_datos()
alumno_3.total_resultado()

alumno_4 = Alumno()
alumno_4.anotar_datos()
alumno_4.imprimir_datos()
alumno_4.total_resultado()