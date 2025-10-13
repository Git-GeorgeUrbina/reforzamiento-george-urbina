'''
7. Desarrolla una clase Agenda que administrará contactos. Dentro de una lista se debe almacenar un
diccionario para cada contacto el nombre, el teléfono, email y DNI. Deberá tener los siguientes métodos:
Añadir contacto, Mostrar contactos y Buscar contacto (Por DNI) Estructura de la lista cada vez que vas
agregando un contacto:
contactos = [
{‘nombre’: “Luis”, ‘telefono’: “997667945”, ‘email’: “luishh@gmail.com”, ‘dni’: 44234239},
{‘nombre’: “Milagros”, ‘telefono’: “997654687”, ‘email’: “milagros19c@gmail.com”, ‘dni’: 43423211}
]
Agregar por lo menos 4 personas (instanciándolas) para poder luego realizar la búsqueda de estas personas
en la agenda y saber si existen, en caso contrario indicar: “´Nombre´ no se encuentra anotado en la agenda”
'''

class Agenda:
    def __init__(self):
        self.contactos = []

    def añadir_contacto(self, nombre, telefono, email, dni):
        contacto = {'nombre': nombre, 'telefono': telefono, 'email': email, 'dni': dni}
        self.contactos.append(contacto)
        print("Contacto '{}' se ha agregado".format(nombre))

    def mostrar_contactos(self):
        if len(self.contactos) == 0:
            print("Agenda vacía")
        else:
            print("\nContacto en lista:")
            for contac in self.contactos:
                print("Nombre: {}, Teléfono: {}, Email: {}, DNI: {}".format(contac['nombre'], contac['telefono'], contac['email'], contac['dni']))

    def buscar_contacto(self, dni):
        existe = False
        for busc in self.contactos:
            if busc['dni'] == dni:
                print("\nContacto encontrado:")
                print("Nombre: {},Teléfono: {}, Email: {}, DNI: {}".format(busc['nombre'],busc['telefono'], busc['email'], busc['dni']))
                existe = True
                break

        if not existe:
            print("\nContacto No encontrado:")
            print("la persona con DNI {} no se encuentra anotado en la agenda".format(dni))


total_agenda = Agenda()

total_agenda.añadir_contacto("Luis", "997667945", "luishh@gmail.com", 44234239)
total_agenda.añadir_contacto("Milagros", "997654687", "milagros19c@gmail.com", 43423211)
total_agenda.añadir_contacto("Sara", "945789625", "Saracc@gmail.com", 44586879)
total_agenda.añadir_contacto("Isabel", "978541887", "isabelll@gmail.com", 43586247)

total_agenda.mostrar_contactos()

total_agenda.buscar_contacto(43423211)
total_agenda.buscar_contacto(45476289)

