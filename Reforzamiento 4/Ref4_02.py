"""
2.
Agrega un nuevo key llamado “dni” con su respectivo valor y luego mostrar el valor del salario y DNI en consola.
También elimina el key edad de tu diccionario, incluyendo su valor. Mostrar finalmente el diccionario actualizado.
"""

print("\n------------------------------------------")
print("     Reforzamiento 4 - Ejercicio 02")
print("------------------------------------------\n")

diccionario = {'nombre': 'George', 'edad': 41, 'salario': 1500.0}
diccionario['dni']=12345678
print("Salario: {}, dni: {}".format(diccionario['salario'], diccionario['dni']))

del diccionario['edad']
print("Diccionario actualizado: ", diccionario)
