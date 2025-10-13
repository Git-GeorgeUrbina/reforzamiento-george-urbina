'''
2. Creando un archivo principal (main.py) donde llamará a un módulo (operaciones.py) el cuál contendrá las siguientes funciones:
- La primera función cargará a 3 números enteros que pedirá al usuario que ingrese por consola un valor.
- La segunda función solamente obtendrá la media de estos valores.
- La última función te indicará cuál es el mayor de los 3 números
- Desde el archivo principal importar al módulo y las funciones correspondiente usando las funciones anteriormente creadas en el módulo.
- Usarlo al menos para 3 casos distintos.
'''

from operaciones import solicitar_numeros, obtener_media, obtener_mayor

print("\nCASO 1 ")
numeros_1 = solicitar_numeros()
print("Números ingresados:", numeros_1)
print("Media:", obtener_media(numeros_1))
print("Mayor:", obtener_mayor(numeros_1))
print()

print("\nCASO 2 ")
numeros_2 = solicitar_numeros()
print("Números ingresados:", numeros_2)
print("Media:", obtener_media(numeros_2))
print("Mayor:", obtener_mayor(numeros_2))
print()

print("\nCASO 3 ")
numeros_3 = solicitar_numeros()
print("Números ingresados:", numeros_3)
print("Media:", obtener_media(numeros_3))
print("Mayor:", obtener_mayor(numeros_3))
print()
