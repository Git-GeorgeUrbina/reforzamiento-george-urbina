"""
Crea un programa que calcule el Índice de Masa Corporal
(IMC) de una persona.
La fórmula es:

En el mensaje también indicar el nombre de la persona indicando su
IMC también
"""

peso = 80
altura = 1.7
imc = peso/pow(altura,2)

print("Luis Vargas tiene un ídice de masa corparal de {}".format(imc))
