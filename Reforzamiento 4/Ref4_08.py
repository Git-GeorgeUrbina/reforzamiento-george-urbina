"""
8. Crear una agenda basada en un diccionario donde los key serán los nombres
de las personas y sus “values” serán los números de teléfono de c/u.
Ingresarás por consola el nombre y el número de cada persona que serán
registrados en la agenda.
El programa también te permitirá buscar por nombre en el diccionario en caso
no exista mostrar un mensaje de “No se encuentra registrado en la agenda”
"""
agenda = {}

while True:
    print("\n--- Menú de la Agenda ---")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Salir")

    opcion = input("Selecciona una opción (1/2/3): ")

    if opcion == "1":
        nombre = input("Ingresa el nombre: ").strip()
        telefono = input("Ingresa el número de teléfono: ").strip()
        agenda[nombre] = telefono
        print(f"Contacto '{nombre}' agregado correctamente.")

    elif opcion == "2":
        nombre = input("Ingresa el nombre a buscar: ").strip()
        if nombre in agenda:
            print(f"Teléfono de {nombre}: {agenda[nombre]}")
        else:
            print("No se encuentra registrado en la agenda.")

    elif opcion == "3":
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida. Intenta de nuevo.")