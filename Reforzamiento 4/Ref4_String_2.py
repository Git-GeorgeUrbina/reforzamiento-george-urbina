"""
2. Crear un programa que cuente cuántas veces aparece cada vocal en la
oración. Ignorar mayúsculas/minúsculas
Input: “Programación en Python”
Output:
a: 2
e: 1
i: 1
o: 2
u: 0
Métodos útiles: lower() y count()
"""

frase = input("Ingrese una oración: ")
frase = frase.lower()
vocales = "aeiou"

for vocal in vocales:
    print("{}: {}".format(vocal,frase.count(vocal)))