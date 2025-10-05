"""
2. Crear una función y dentro la respectiva excepción o excepciones para el
siguiente bloque de código para que tu programa no se bloquee, ya que solo
aceptará datos tipos entero y además imprimir un mensaje al usuario la causa
y/o solución. También debe indicar el índice donde ingresarás este nuevo dato,
si el índice está fuera de rango indicárselo al usuario:
lista = [2, 6, 10, 4, 5, 23, 1]
lista[10]: No es posible ingresar el dato, índice fuera de rango
- Usarás dos tipos diferentes de excepciones (IndexError TypeError) y
- Usarás la función al menos 3 veces incluyendo un caso de error
"""

def operacion(lista, indice, valor_nuevo):
    try:
        #indice = int(input("Ingresa la posicion a ingresar el valor: "))
        indice = int(indice)
        valor_nuevo = int(valor_nuevo)

        if indice < 0 or indice > len(lista) -1:
            raise IndexError
        else:
            #valor_nuevo = int(input("Ingresa nuevo valor: "))
            lista.insert(indice, valor_nuevo)
        print(lista)
    except IndexError:
        print("No es posible ingresar el dato, índice fuera de rango")
    except ValueError:
        print("Error: los datos deben tipo entero")
    else:
        print("El valor se agregó")
    finally:
        print("Operación finalizada\n")

lista = [2, 6, 10, 4, 5, 23, 1]

operacion(lista,0, 17)
operacion(lista,50, 11)
operacion(lista,4, "nueve")