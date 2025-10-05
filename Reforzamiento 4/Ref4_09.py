"""
9. Una empresa desea gestionar las facturas pendientes que tiene por pagar,
para esto se creará un diccionario donde tendrá por key el número de factura
“00054” y su value será el coste de la factura. El programa tendrá la opción
de pedir nueva factura (por consola) que se agregará al diccionario. Cada vez
que el área de contabilidad pague una factura se pedirá el número de factura
que fue cancelada, si existe mostrar un mensaje donde indicará “La factura
ya está cancelada” caso contrario “El número de factura no existe”

Considerar que cada vez que se realice algún pago o ingreso de una nueva
factura se mostrará inmediatamente al diccionario actualizado.
"""

facturas = {}

while True:
    print("\n--- GESTIÓN DE FACTURAS ---")
    print("1. Registrar nueva factura")
    print("2. Pagar una factura")
    print("3. Mostrar facturas pendientes")
    print("4. Salir")

    opcion = input("\nElija una opción: ")

    if opcion == "1":
        numero = input("Ingrese el número de factura: ")
        if numero in facturas:
            print("Esa factura ya existe.")
        else:
            monto = float(input("Ingrese el monto de la factura: "))
            facturas[numero] = monto
            print("Factura registrada correctamente.")
        print("Facturas actuales:", facturas)

    elif opcion == "2":
        numero = input("Ingrese el número de factura que desea pagar: ")
        if numero in facturas:
            del facturas[numero]
            print("La factura ya está cancelada.")
        else:
            print("El número de factura no existe.")
        print("Facturas pendientes de pago: ", facturas)

    elif opcion == "3":
        if facturas:
            print("\nFacturas pendientes:")
            for num, monto in facturas.items():
                print("Factura {} con valor S/{}".format(num, monto))
        else:
            print("No hay facturas pendientes")

    elif opcion == "4":
        print("Hasta luego...")
        break
    else:
        print("Ingrese una opción válida!!!.")