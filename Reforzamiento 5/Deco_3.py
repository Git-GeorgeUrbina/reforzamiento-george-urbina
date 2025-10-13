'''
3. Crear un decorador conteo_parametros(funcion) donde imprimirá la cantidad de argumentos que tiene la
función a decorar usando *args y
**kwargs.
Mensaje previo “La cantidad de argumentos que tiene la función es” mensaje post “La función decoradora
terminó de ejecutarse correctamente”
Ejemplo: Al usar una función suma que creamos: suma(4, 1, 10, 2, 50, 64)
Salida:
“La cantidad de argumentos que tiene la función es 5”
“La función decoradora terminó de ejecutarse correctamente”
Consideración:
Todos los parámetros ingresados deben ser enteros, caso sean String alguno de ellos indicar al usuario:
“Solo está admitido datos enteros, no se podrá realizar la suma”
Usar la función al menos 3 veces
'''

def conteo_parametros(funcion):
    def funcionIntermedia(*args, **kwargs):
        total = len(args) + len(kwargs)
        print("La cantidad de argumentos que tiene la función es: {}".format(total))

        todos_enteros = all(isinstance(arg, int) for arg in args) and \
                        all(isinstance(valor, int) for valor in kwargs.values())

        if not todos_enteros:
            print("Solo está admitido datos enteros, no se podrá realizar la suma")
            return None

        resultado = funcion(*args, **kwargs)

        print("La función decoradora terminó de ejecutarse correctamente")
        return resultado
    return funcionIntermedia

@conteo_parametros
def suma(*args, **kwargs):
    return sum(args) + sum(kwargs.values())


print()
resultado_1 = suma(3, 17, 25, 3, 28)
print("Resultado:", resultado_1)
print()

resultado_2 = suma(11, 25, a=15, b=37)
print("Resultado:", resultado_2)
print()

resultado_3 = suma(7, 9, "texto", 3)
print("Resultado:", resultado_3)
