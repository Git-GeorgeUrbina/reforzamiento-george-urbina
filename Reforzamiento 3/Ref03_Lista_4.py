"""
4. Tienes una lista con 5 nombres de estudiantes. Crear un programa que te
pedirá ingresar el nombre de un estudiante, la cuál será eliminada de lista
inicial, en caso que no exista en la lista mostrar un mensaje donde indique
que no se encuentre en la lista y luego esta será agregada a la lista.
Finalmente mostrar la lista actualizada en consola.
"""
lst = ["Miguel","Mario","Rosa","Juana","Daniel"]
print("Lista inicial:", lst)

estudiante = "Rosa"
existe_alumno = False

if lst[0] == estudiante:
    existe_alumno = True
    lst.pop(0)
elif lst[1] == estudiante:
    existe_alumno = True
    lst.pop(1)
elif lst[2] == estudiante:
    existe_alumno = True
    lst.pop(2)
elif lst[3] == estudiante:
    existe_alumno = True
    lst.pop(3)
elif lst[4] == estudiante:
    existe_alumno = True
    lst.pop(4)

if existe_alumno == False:
    lst.append(estudiante)

print("Lista actualizada:", lst)