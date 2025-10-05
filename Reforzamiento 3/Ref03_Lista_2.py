"""
2. Crear un programa en Python donde tendrás una lista con 6 departamentos,
el programa te pedirá ingresar 2 departamentos el cual el segundo
departamento que ingreses sustituirá al primero de la lista.
"""

lst_departamentos = ["Amazonas","Arequipa","Apurímac","Lima","La Libertad","Lambayeque"]
print(lst_departamentos)
lst_departamentos.append("San Martín")
print(lst_departamentos)
lst_departamentos.pop(0)
print(lst_departamentos)
lst_departamentos.insert(0,"Cusco")
print(lst_departamentos)