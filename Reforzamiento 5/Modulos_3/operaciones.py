import random

def generar_numeros_aleatorios():
    numeros = []
    for i in range(0,30):
        numeros.append( [random.randint(0, 100)])

    print("Lista generada:", numeros)
    return numeros

def ordenar_lista(numeros):
    numeros_ordenados = sorted(numeros)
    print("Lista ordenada: ", numeros_ordenados)
    return numeros_ordenados

def obtener_mayor(numeros):
    mayor = max(numeros)
    print("El número mayor es: ", mayor)
    return mayor