from datos import guardar
from datos import buscar_placa

def buscar_cliente_por_cedula (datos,cedula):
    for cliente in datos ["clientes"]:
        if cliente ["cedula"] == cedula:
            return cliente

    return None

def registrar_cliente (datos, nombre, cedula, celular):
    nombre = nombre.strip()
    cedula = cedula.strip()
    celular = celular.strip()

    if not nombre or not cedula or not celular:
        return False, "\nError: debes llenar nombre, cedula y celular."

    if buscar_cliente_por_cedula(datos, cedula) is not None:
        return False, "\nError: ya existe un cliente registrado con esta cedula."

    if not celular.isdigit():
        return False, "\nError: el celular solo debe tener numeros"

    nuevo_cliente = {
        "nombre" : nombre,
        "cedula" : cedula,
        "celular" : celular,
    }

    datos["clientes"].append(nuevo_cliente)
    guardar(datos)
    return True, f"Cliente {nombre} registrado con exito."

import re

PATRON_PLACA = re.compile(r"^[A-Z]{3}[0-9]{2}[A-Z]$")


def buscar_moto_por_placa(datos, placa):
    for moto in datos["motos"]:
        if moto["placa"] == placa:
            return moto
    return None


def validar_placa_formato(placa):
    return bool(PATRON_PLACA.match(placa))


def registrar_moto(datos, placa, marca, modelo, kilometraje, cedula_cliente):
    placa = placa.strip().upper()
    marca = marca.strip()
    modelo = modelo.strip()
    kilometraje_texto = str(kilometraje).strip()
    cedula_cliente = cedula_cliente.strip()

    if not placa or not marca or not modelo or not kilometraje_texto or not cedula_cliente:
        return False, "\nError: debes llenar placa, marca, modelo, kilometraje y cédula del cliente."

    if not validar_placa_formato(placa):
        return False, "\nError: la placa debe tener el formato ABC12D (3 letras, 2 números y 1 letra en mayúsculas)."

    if buscar_moto_por_placa(datos, placa) is not None:
        return False, "\nError: ya existe una moto registrada con esa placa."

    if buscar_cliente_por_cedula(datos, cedula_cliente) is None:
        return False, "\nError: no existe un cliente con esa cédula. Registra primero al cliente."

    if not kilometraje_texto.isdigit():
        return False, "\nError: el kilometraje debe ser un número entero positivo."

    kilometraje_num = int(kilometraje_texto)

    nueva_moto = {
        "placa": placa,
        "marca": marca,
        "modelo": modelo,
        "kilometraje": kilometraje_num,
        "cedula_cliente": cedula_cliente,
    }
    datos["motos"].append(nueva_moto)
    guardar(datos)
    return True, f"\nMoto {placa} registrada correctamente."
