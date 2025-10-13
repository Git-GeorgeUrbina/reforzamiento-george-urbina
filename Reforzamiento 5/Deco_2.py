'''
2. Haciendo el uso de *args y **kwargs aplicarlo debidamente para decorar una función que recibirá 6
argumentos los cuales se multiplicarán entre ellos (3 de ellos serán usado con **kwargs) Mensaje previo
al usar el decorador “Está por ejecutarse la función” y mensaje luego de usar el decorador “La función
ha sido ejecutado correctamente”
Usar la función decorada al menos 3 veces
'''

def mensaje(func):
    def funcionIntermedia(*args, **kwargs):
        print("Está por ejecutarse la función")

        resultado = func(*args, **kwargs)

        print("La función ha sido ejecutado correctamente")
        return resultado

    return funcionIntermedia

@mensaje
def multiplicar(a, b, c, **kwargs):
    producto = a * b * c
    for key, value in kwargs.items():
        producto = producto * value
    print("Resultado de la multiplicación: {}".format(producto))

    return producto

print()
multiplicar(1, 2, 3, d=4, e=5, f=6)
print()
multiplicar(3, 12, 1, d=10, e=11, f=11)
print()
multiplicar(2, 9, 3, d=3, e=2, f=1)
