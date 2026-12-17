from datos import cargar_datos
from logyca import abrir_orden, registrar_cliente, registrar_moto
from logyca import registrar_moto

def mostrar_menu ():
    print("\n--- MOTO RAPIDO - MENU PRINCIPAL ---")
    print("1. Registrar cliente")
    print("2. Registrar moto")
    print("3. Abrir orden de servicio")
    print("0. Salir")

def registro_cliente (datos):
    print("\n--- Registrar cliente ---\n")
    nombre = input("Ingresa el nombre completo del cliente: ")
    cedula = input("Ingresa la cedula del cliente: ")
    celular = input("Ingresa el numero de celular del cliente: ")

    exito, mensaje = registrar_cliente(datos, nombre, cedula, celular)
    print(mensaje)

def opcion_registrar_moto(datos):
    print("\n--- Registrar moto ---")
    placa = input("Placa (ej. ABC12D): ")
    marca = input("Marca: ")
    modelo = input("Modelo: ")
    kilometraje = input("Kilometraje: ")
    cedula_cliente = input("Cédula del cliente: ")

    exito, mensaje = registrar_moto(datos, placa, marca, modelo, kilometraje, cedula_cliente)
    print(mensaje)

def opcion_abrir_orden(datos):
    print("\n--- Abrir orden de servicio ---")
    placa = input("Placa de la moto (ej. ABC12D): ")
    descripcion = input("¿Qué le pasa a la moto?: ")

    exito, mensaje = abrir_orden(datos, placa, descripcion)
    print(mensaje)

def main():
    datos = cargar_datos()

    while True:
        mostrar_menu()
        opcion = input("\nElige una opcion: ").strip()

        if opcion == "1":
            registro_cliente(datos)

        elif opcion =="2":
            opcion_registrar_moto(datos)

        elif opcion == "3":
            opcion_abrir_orden(datos)

        elif opcion == "0":
            print("\nEscogiste la opcion de salir")
            print("Saliendo del programa...\n")
            break

        else:
            print("\nLa opcion que elegiste no es valida, vuelve a intentarlo")

if __name__== "__main__":
    main()