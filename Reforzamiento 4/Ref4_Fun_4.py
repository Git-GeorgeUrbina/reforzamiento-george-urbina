"""
4.Pedir al usuario que ingrese un nombre y apellidos el cual será usada
por un parámetro para una función que se creará e indicará cuantas letras
tiene el nombre solamente. Usar la función un mínimo de dos veces para dos
personas e indicar quien tiene el nombre con mayor número de caracteres
(condicional)
"""

def contar_letras_nom ():
    nombre_apellido = input("\nIngresar nombre y apellido: ")
    nombre = nombre_apellido.split()[0]
    total = len(nombre)
    print ("El nombre {} tiene {} letras". format(nombre, total))
    return nombre, total

nom_1, total_1 = contar_letras_nom ()
nom_2, total_2 = contar_letras_nom ()

if total_1>total_2:
    print ("\n{} tiene mas letras que {}".format(nom_1, nom_2))
elif total_2>total_1:
    print("\n{} tiene mas letras que {}".format(nom_2, nom_1))
else:
    print("\n{} tiene la misma cantidad de letras que {}".format(nom_1, nom_2))