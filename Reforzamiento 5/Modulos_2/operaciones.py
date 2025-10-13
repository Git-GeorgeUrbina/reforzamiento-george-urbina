
def solicitar_numeros():
    numeros = []
    for i in range(1, 4):
        while True:
            try:
                num = int(input("Ingrese el número {}: ".format(i)))
                numeros.append(num)
                break
            except ValueError:
                print("Por favor, ingrese un número entero válido.")
    return numeros

def obtener_media(numeros):
    return sum(numeros) / len(numeros)

def obtener_mayor(numeros):
    return max(numeros)