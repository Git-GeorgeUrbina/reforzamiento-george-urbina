"""
1. Dada una frase u oración encontrar que palabra es la que tiene más
caracteres y cuántos caracteres tiene
Input: “La programación en Python es poderosa”
Output: “programación” – 12 caracteres
"""
frase = input("Ingresar una frase: ")

palabras = frase.split()
palabra_larga = max(palabras)
print("'{}' - {} caracteres.".format(palabra_larga, len(palabra_larga)))