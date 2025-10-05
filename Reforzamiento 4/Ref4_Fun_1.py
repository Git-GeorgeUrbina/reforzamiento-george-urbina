"""
Pedir dos números positivos mediante terminal al usuario. Mostrar
como salida el número cuya sumatoria de dígitos es el mayor y los números
cuya sumatoria de dígitos es menor que 10. Utilizar una o más funciones, según
sea conveniente.
"""

def suma_digitos(numero):
    suma=0
    for d in str(numero):
        suma = suma + int(d)
    return suma

num1 = int(input("Ingrese el primer número positivo: "))
num2 = int(input("Ingrese el segundo número positivo: "))

suma1 = suma_digitos(num1)
suma2 = suma_digitos(num2)

if suma1 > suma2:
    print("El número {} tiene la mayor suma de dígitos ({}).".format(num1, suma1))
elif suma2 > suma1:
    print("El número {} tiene la mayor suma de dígitos ({}).".format(num2, suma2))
else:
    print("Ambos tienen la misma suma de dígitos ({}).".format(suma1))

if suma1 < 10:
    print("{} suma de dígitos = {}".format(num1, suma1))
if suma2 < 10:
    print("{} suma de dígitos = {}".format(num2, suma2))
if suma1 >= 10 and suma2 >= 10:
    print("Ninguno de los números tiene suma de dígitos menor que 10.")