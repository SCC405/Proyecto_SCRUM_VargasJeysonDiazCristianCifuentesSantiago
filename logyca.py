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

def validar_placa(placa):
    placa=placa.upper()
    if len(placa)==6 and placa[0:3].isalpha() and placa[3:5].isdigit() and placa[5].isalpha():
        if buscar_placa(placa) is not None:
            print("La placa ya se encuentra registrada")
            return None  
        return placa
    else:
        print("La placa debe tener el formato ABC12D")
        return None
    