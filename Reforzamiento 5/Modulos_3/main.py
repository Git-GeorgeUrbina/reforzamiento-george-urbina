'''
3. Creando un archivo principal (main.py) donde importará a un módulo (operaciones.py) el cuál contendrá las siguientes funciones:
- Una función que genere 30 números enteros aleatorios entre 0 y 100, y muestre en pantalla esta lista de números aleatorios
- Otra función que ordene los valores de una lista y volver a mostrarla en pantalla
- Otra función que me indicará cuál es el mayor de todos estos números de la lista
Uso de la función random:
'''

from operaciones import generar_numeros_aleatorios, ordenar_lista, obtener_mayor

numeros = generar_numeros_aleatorios()
numeros_ordenados = ordenar_lista(numeros)
mayor = obtener_mayor(numeros_ordenados)