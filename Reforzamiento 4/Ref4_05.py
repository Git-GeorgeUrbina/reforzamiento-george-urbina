"""
Ingresar el nombre de tu carrera dentro de los valores que tienes en tu diccionario.
-
Mostrar en consola los valores de tu carrera y nombre agregándolos a una variable c/u
"""

print("\n------------------------------------------")
print("     Reforzamiento 4 - Ejercicio 05")
print("------------------------------------------\n")

diccionario = {'nombre': 'George', 'edad': 41, 'salario': 1500.0}
diccionario['carrera'] = "Ing. Sistemas"

print(diccionario)

carrera, nombre = diccionario['carrera'], diccionario['nombre']

print('{}, {}'.format(carrera, nombre))