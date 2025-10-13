'''
1. Queremos consumir un JSON que se encuentra alojado en la nube el cual nos traerá los datos de una
persona como la edad, nombre, email, dirección o nombre de la compañía en donde trabaja.
La url a consumir usando Python es la siguiente: https://jsonplaceholder.typicode.com/users
Obtener respectivamente los valores necesarios para formar la siguiente oración:
Bienvenido “nombre” “apellido”, usted tiene “edad” años. El correo que nos proporcionó es “correo” y
la compañía actual donde trabaja se llama “nombreCompañía”. Dentro de sus datos también encontramos
una website que es: “nombreWeb”
Finalmente agregar un usuario al json obtenido, pero sólo con los datos de nombre, apellido, edad y
compañía donde trabaja y finalmente mostrarlo en consola (sólo ese usuario nuevo)
'''

import requests
import random

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

if response.status_code == 200:
    usuarios = response.json()

    print("\nDatos de Personas: \n")
    for usuario in usuarios[:5]:
        nombre_completo = usuario['name']
        nombre_dividido = nombre_completo.split()
        nombre = nombre_dividido[0]
        apellido = nombre_dividido[-1] if len(nombre_dividido) > 1 else ""
        edad = random.randint(20, 60)
        correo = usuario['email']
        compania = usuario['company']['name']
        website = usuario['website']

        print(f"Bienvenido {nombre} {apellido}, usted tiene {edad} años. El correo que nos proporcionó es {correo} y la compañía actual donde trabaja se llama {compania}. Dentro de sus datos también encontramos una website que es: {website}")

    nuevo_usuario = {
        "nombre": "Germán",
        "apellido": "Castillo",
        "edad": 19,
        "compania": "MyCompany"
    }

    print("\n Nueva Persona agregada al JSON: ")
    print(nuevo_usuario)

else:
    print("Error al obtener los datos. Código de estado:", response.status_code)
