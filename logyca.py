import re
from datetime import datetime

from datos import guardar

PATRON_PLACA = re.compile(r"^[A-Z]{3}[0-9]{2}[A-Z]$")


def buscar_cliente_por_cedula(datos, cedula):
    cedula = str(cedula).strip()
    for cliente in datos["clientes"]:
        if str(cliente.get("cedula", "")).strip() == cedula:
            return cliente
    return None


def registrar_cliente(datos, nombre, cedula, celular):
    nombre = nombre.strip()
    cedula = cedula.strip()
    celular = celular.strip()

    if not nombre:
        return False, "Error: debes llenar el campo de nombre"

    if not cedula:
        return False, "Error: debes llenar el campo de cedula"

    if not celular:
        return False, "Error: deber llenar el campo de celular"

    if buscar_cliente_por_cedula(datos, cedula) is not None:
        return False, "Error: ya existe un cliente registrado con esta cedula."

    if not cedula.isdigit():
        return False, "Error: la cedula solo debe tener numeros."

    if not celular.isdigit():
        return False, "Error: el celular solo debe tener numeros."

    nuevo_cliente = {
        "nombre": nombre,
        "cedula": cedula,
        "celular": celular,
    }

    datos["clientes"].append(nuevo_cliente)
    guardar(datos)
    return True, f"Cliente {nombre} registrado con exito."


def buscar_moto_por_placa(datos, placa):
    placa = placa.strip().upper()
    for moto in datos["motos"]:
        if str(moto.get("placa", "")).strip().upper() == placa:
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
        return False, "Error: debes llenar placa, marca, modelo, kilometraje y cédula del cliente."

    if not validar_placa_formato(placa):
        return False, "Error: la placa debe tener el formato ABC12D (3 letras, 2 números y 1 letra en mayúsculas)."

    if buscar_moto_por_placa(datos, placa) is not None:
        return False, "Error: ya existe una moto registrada con esa placa."

    if buscar_cliente_por_cedula(datos, cedula_cliente) is None:
        return False, "Error: no existe un cliente con esa cédula. Registra primero al cliente."

    if not kilometraje_texto.isdigit():
        return False, "Error: el kilometraje debe ser un número entero positivo."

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
    return True, f"Moto {placa} registrada correctamente."


def buscar_orden_abierta_por_placa(datos, placa):
    placa = placa.strip().upper()
    for orden in datos["ordenes"]:
        if str(orden.get("placa", "")).strip().upper() == placa and orden.get("estado") != "Entregada":
            return orden
    return None


def abrir_orden(datos, placa, descripcion):
    placa = placa.strip().upper()
    descripcion = descripcion.strip()

    if not placa or not descripcion:
        return False, "Error: debes ingresar la placa y lo que le pasa a la moto."

    if buscar_moto_por_placa(datos, placa) is None:
        return False, "Error: esa placa no está registrada. Primero hay que registrar la moto."

    if buscar_orden_abierta_por_placa(datos, placa) is not None:
        return False, "Error: esa moto ya está en el taller con una orden abierta."

    max_numero = max((orden.get("numero", 0) for orden in datos["ordenes"]), default=0)
    numero_orden = max_numero + 1
    fecha_ingreso = datetime.now().strftime("%Y-%m-%d %H:%M")

    nueva_orden = {
        "numero": numero_orden,
        "placa": placa,
        "descripcion": descripcion,
        "fecha_ingreso": fecha_ingreso,
        "estado": "Recibida",
        "fecha_entrega": None,
    }

    datos["ordenes"].append(nueva_orden)
    guardar(datos)
    return True, f"Orden #{numero_orden} creada para la moto {placa} (Estado: Recibida, Fecha: {fecha_ingreso})."

ESTADOS_ORDEN = [
    "Recibida",
    "Diagnóstico",
    "Reparación",
    "Lista",
    "Entregada",
]


def obtener_info_avance_orden(datos, placa):
    """Devuelve la orden abierta y su próximo estado, o un mensaje de error."""
    placa = placa.strip().upper()
    if not placa:
        return None, None, "Error: debes ingresar la placa de la moto."

    orden = buscar_orden_abierta_por_placa(datos, placa)
    if orden is None:
        return None, None, f"Error: la moto {placa} no tiene una orden abierta."

    estado_actual = orden.get("estado", "")
    if estado_actual not in ESTADOS_ORDEN:
        return None, None, f"Error: el estado '{estado_actual}' no es válido."

    indice_actual = ESTADOS_ORDEN.index(estado_actual)
    if indice_actual >= len(ESTADOS_ORDEN) - 1:
        return orden, None, f"La orden de la moto {placa} ya está en Entregada y no admite más cambios."

    siguiente_estado = ESTADOS_ORDEN[indice_actual + 1]
    return orden, siguiente_estado, None

def obtener_celular_cliente_por_placa(datos, placa):
    """Busca el celular del cliente dueño de la moto asociada a la placa."""
    moto = buscar_moto_por_placa(datos, placa)
    if moto is None:
        return "No registrado"

    cedula = moto.get("cedula_cliente", "")
    cliente = buscar_cliente_por_cedula(datos, cedula)
    if cliente is None:
        return "No registrado"

    celular = str(cliente.get("celular", "")).strip()
    return celular if celular else "No registrado"


def avanzar_estado_orden(datos, placa):
    """Avanza la orden abierta de la placa al siguiente estado y guarda en JSON."""
    orden, siguiente_estado, error = obtener_info_avance_orden(datos, placa)
    if error is not None:
        return False, error

    orden["estado"] = siguiente_estado

    if siguiente_estado == "Lista":
        celular_cliente = obtener_celular_cliente_por_placa(datos, orden["placa"])
        guardar(datos)
        return (
            True,
            f"La moto {orden['placa']} pasó a Lista "
            f"(Celular cliente para avisar entrega: {celular_cliente}).",
        )

    if siguiente_estado == "Entregada":
        orden["fecha_entrega"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        guardar(datos)
        return (
            True,
            f"La moto {orden['placa']} pasó a Entregada "
            f"(Fecha de entrega: {orden['fecha_entrega']}).",
        )

    guardar(datos)
    return True, f"La moto {orden['placa']} pasó a {siguiente_estado}."

def consultar_estado_por_placa(datos, placa):
    """Muestra en qué va la moto: estado, fecha de ingreso y lo que le pasa."""
    placa = placa.strip().upper()
    if not placa:
        return False, "Error: debes ingresar la placa de la moto."
    if buscar_moto_por_placa(datos, placa) is None:
        return False, f"No hay ninguna moto con la placa {placa}."
    orden = buscar_orden_abierta_por_placa(datos, placa)
    if orden is None:
        return False, f"La moto {placa} no está en el taller: no tiene una orden en curso."
    return True, (
        f"Moto {placa} | Orden #{orden['numero']}\n"
        f"Estado: {orden['estado']}\n"
        f"Fecha de ingreso: {orden['fecha_ingreso']}\n"
        f"Lo que le pasa: {orden['descripcion']}"
    )
    