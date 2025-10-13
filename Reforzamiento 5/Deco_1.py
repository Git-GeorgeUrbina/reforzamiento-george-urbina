'''
1. Crear una función_decoradora que dará los buenos días antes de ejecutar una función_llamada
saludo_inicial(nombre) a ser decorada “Buenos días NOMBRE son las HORA horas con MINUTOS minutos” y
luego de ser ejecutada lanzará un mensaje diciendo “Hasta luego NOMBRE que tenga buen día”.
La función a decorar pedirá el nombre de una persona y retornará el mensaje.
Usar la función decorada al menos 3 veces
'''

import datetime

def buenos_dias(func):
    def funcionIntermedia(nombre):
        ahora = datetime.datetime.now()
        hora = ahora.hour
        minuto = ahora.minute
        print("Buenos días {}, son las {} horas con {} minutos.".format(nombre, hora, minuto))

        resultado = func(nombre)

        print("Hasta luego {}, que tenga buen día.".format(nombre))
        return resultado

    return funcionIntermedia

@buenos_dias
def saludo_inicial(nombre):
    return "Hola {}, este es tu mensaje personalizado.".format(nombre)

print()
print(saludo_inicial("Tom"))
print()
print(saludo_inicial("Lucas"))
print()
print(saludo_inicial("Lily"))