"""
3.
Convertir tu diccionario a una lista y mostrar en consola el tipo de datos final que tienes.
"""

print("\n------------------------------------------")
print("     Reforzamiento 4 - Ejercicio 03")
print("------------------------------------------\n")

diccionario = {'nombre': 'George', 'edad': 41, 'salario': 1500.0}
lista = list(diccionario.values())

for dato in lista:
    print("El Tipo de dato de {}: {} ".format(dato, type(dato)))
