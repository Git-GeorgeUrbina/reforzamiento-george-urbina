"""
3. Escribe un programa que reciba dos flotantes, luego estos
pasarán a ser convertidos en enteros. Indique si el primero es
múltiplo del segundo. Usar mod para la verificación si el residuo
es 0
"""

var_flt_1 = 7.8
var_flt_2 = 3.4

var_int_1 = int(var_flt_1)
var_int_2 = int(var_flt_2)

if var_int_1 % var_int_2 == 0:
    print("Es número {} es múltiplo de {}".format(var_int_1, var_int_2))
else:
    print("Es número {} NO es múltiplo de {}".format(var_int_1, var_int_2))