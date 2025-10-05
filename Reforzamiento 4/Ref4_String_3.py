"""
3. Pide al usuario que ingrese una frase y una palabra, obtén si la palabra está
dentro de la oración sin importar si está en mayúsculas o minúsculas.
En caso que aparezca, indica la posición del primer carácter en donde
empieza
Input: frase = “Python y sus enormes ventajas”, palabra = “Python”
Output: “Python aparece en la posición 0”
Métodos útiles: lower() y find()
"""

frase = input("Ingrese una frase: ")
palabra = input("Ingrese una palabra a buscar: ")

frase_min = frase.lower()
palabra_min = palabra.lower()

posicion = frase_min.find(palabra_min)

if posicion != -1:
    print('"{}" aparece en la posición {}'.format(palabra, posicion))
else:
    print('"{}" no se encuentra en la frase'.format(palabra))