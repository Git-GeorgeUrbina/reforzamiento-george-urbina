import math

def ingresar_numero():
    while True:
        valor = input("Ingrese un número entero: ")
        if valor.isnumeric():
            return int(valor)
        else:
            print("Error: Solo se permiten números enteros.")

def raiz_cuadrada(numero):
    raiz = math.sqrt(numero)
    print(f"La raíz cuadrada de {numero} es: {raiz}")
    return raiz

def potencias(numero):
    resultado = {
        "cuadrado": math.pow(numero, 2),
        "cubo": math.pow(numero, 3)
    }
    print(f"El cuadrado de {numero} es: {resultado['cuadrado']}")
    print(f"El cubo de {numero} es: {resultado['cubo']}")
    return resultado