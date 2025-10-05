"""
4.
Crear un diccionario con 6 departamentos del país.
- Borrar cualquier departamento, usando la palabra reservada del.
- Actualizar el penúltimo departamento por otro.
- Comprobar que no existe este departamento borrado dentro del diccionario.
"""

print("\n------------------------------------------")
print("     Reforzamiento 4 - Ejercicio 04")
print("------------------------------------------\n")

departamentos = {
    'amazonas': 'Amazonas',
    'loreto': 'Loreto',
    'lambayeque': 'Lambayeque',
    'lima': 'Lima',
    'ucayali': 'Ucayali',
    'tacna': 'Tacna'
    }

print('Diccionario original: ', departamentos)
del departamentos['lima']

print('Eliminando un departamento: ', departamentos)

total_departamentos = len(departamentos)
x = 0
for y in departamentos:
    if x == total_departamentos - 2:
        departamentos[y] = 'San Martín'

    x = x + 1
print("Actualizando el penúltimo departamento: ", departamentos)

if "lima" in departamentos.values():
    print ("Existe el departamento eliminado")
else:
    print ("No Existe el departamento eliminado")

