import json
import os

archivo = "agenda.json"

# cargar datos
def cargar_datos():
    if os.path.exists(archivo):
        with open(archivo, "r") as f:
            return json.load(f)
    return []

# guardar datos
def guardar_datos(datos):
    with open(archivo, "w") as f:
        json.dump(datos, f, indent=4)

# insertar registro
def insertar():
    datos = cargar_datos()

    contacto = {
        "nombre": input("Nombre: "),
        "apellido": input("Apellido: "),
        "fecha_nacimiento": input("Fecha de nacimiento: "),
        "direccion": input("Direccion: "),
        "genero": input("Genero: "),
        "estado_civil": input("Estado civil: "),
        "movil": input("Movil: "),
        "telefono": input("Telefono: "),
        "correo": input("Correo electronico: ")
    }

    datos.append(contacto)
    guardar_datos(datos)

    print("Registro guardado")

# buscar registro
def buscar():
    datos = cargar_datos()
    nombre = input("Nombre a buscar: ")

    for contacto in datos:
        if contacto["nombre"].lower() == nombre.lower():
            print(contacto)
            return

    print("No encontrado")

# modificar registro
def modificar():
    datos = cargar_datos()
    nombre = input("Nombre del contacto a modificar: ")

    for contacto in datos:
        if contacto["nombre"].lower() == nombre.lower():

            contacto["apellido"] = input("Nuevo apellido: ")
            contacto["direccion"] = input("Nueva direccion: ")
            contacto["movil"] = input("Nuevo movil: ")

            guardar_datos(datos)

            print("Registro actualizado")
            return

    print("Contacto no encontrado")

# eliminar registro
def eliminar():
    datos = cargar_datos()
    nombre = input("Nombre del contacto a eliminar: ")

    for contacto in datos:
        if contacto["nombre"].lower() == nombre.lower():
            datos.remove(contacto)
            guardar_datos(datos)
            print("Contacto eliminado")
            return

    print("Contacto no encontrado")

# menu
while True:

    print("\nAGENDA ELECTRONICA")
    print("1. Insertar registro")
    print("2. Buscar registro")
    print("3. Modificar registro")
    print("4. Eliminar registro")
    print("5. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        insertar()

    elif opcion == "2":
        buscar()

    elif opcion == "3":
        modificar()

    elif opcion == "4":
        eliminar()

    elif opcion == "5":
        break