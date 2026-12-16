from datos import cargar_datos
from logyca import registrar_cliente

def mostrar_menu ():
    print("\n--- MOTO RAPIDO - MENU PRINCIPAL ---")
    print("1. Registrar cliente")
    print("0. Salir")

def registro_cliente (datos):
    print("\n--- Registrar cliente ---\n")
    nombre = input("Ingresa el nombre completo del cliente: ")
    cedula = input("Ingresa la cedula del cliente: ")
    celular = input("Ingresa el numero de celular del cliente: ")

    exito, mensaje = registrar_cliente(datos, nombre, cedula, celular)
    print(mensaje)

def main():
    datos = cargar_datos()

    while True:
        mostrar_menu()
        opcion = input("\nElige una opcion: ").strip()

        if opcion == "1":
            registro_cliente(datos)

        elif opcion == "0":
            print("\nEscogiste la opcion de salir")
            print("Saliendo del programa...\n")
            break

        else:
            print("\nLa opcion que elegiste no es valida, vuelve a intentarlo")

if __name__== "__main__":
    main()