"""
6.
Ingresar por consola 4 números mediante consola,
crear un diccionario donde los ‘key’ serán los números indicados y
los valores serán los cubos de las estos keys. Mostrar finalmente este diccionario.
"""

print("\n------------------------------------------")
print("     Reforzamiento 4 - Ejercicio 06")
print("------------------------------------------\n")

diccionario = {}
numero = 0
valor = 0
key = ''
for x in range(0,4):
    numero = int(input("Ingrese un número:"))
    valor = pow(numero,3)
    diccionario[str(numero)] = str(valor)

print(diccionario)