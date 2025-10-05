"""
1.
Crea correctamente un diccionario con los campos de: nombre, edad, salario y edad.
Convierte tu diccionario finalmente a una lista y muestra el resultado en la terminal.
"""

print("\n------------------------------------------")
print("     Reforzamiento 4 - Ejercicio 01")
print("------------------------------------------\n")

diccionario = {'nombre': 'George', 'edad': 41, 'salario': 1500.0}
lista = list(diccionario)
print("Diciconario original: ", diccionario)
print("Lista", list(lista))
print("Lista keys: ", list(diccionario.keys()))
print("Lista values: ", list(diccionario.values()))
print("Lista items: ", list(diccionario.items()))
