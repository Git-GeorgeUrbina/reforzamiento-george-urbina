"""
1. Escribe un programa que convierta cierta cantidad de soles a
dólares, usando un tipo de cambio que se proporciona en el
programa.
Estos valores estarán dentro de sus variables respectivamente.
La salida mostrará tres cambios que hagas respectivamente de
tres montos a convertir.
"""

tipo_cambio = 3.5
monto_1 = 1500
monto_2 = 2350
monto_3 = 4720

cambio_1 = monto_1 / tipo_cambio
cambio_2 = monto_2 / tipo_cambio
cambio_3 = monto_3 / tipo_cambio

print("Monto 1 ({}) / Tipo de Cambio ({}) = {} dólares".format(monto_1, tipo_cambio, cambio_1))
print("Monto 2 ({}) / Tipo de Cambio ({}) = {} dólares".format(monto_2, tipo_cambio, cambio_2))
print("Monto 3 ({}) / Tipo de Cambio ({}) = {} dólares".format(monto_3, tipo_cambio, cambio_3))