import json
def guardar(datos):
    nom_arch = "datos.json"
    with open(nom_arch, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4)

def cargar_datos():
    nom_arch = "datos.json"
    with open(nom_arch, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    return datos

def buscar_placa(placa, mostrar=False):
    datos = cargar_datos()
    placa = placa.strip().upper()

    for moto in datos["motos"]:
        if moto["placa"] == placa:

            if mostrar:
                if moto["estado"] == "Fuera del taller":
                    print("La moto se encuentra fuera del taller")
                else:
                    print(f"Placa: {moto['placa']}")
                    print(f"Estado: {moto['estado']}")
                    print(f"Fecha de ingreso: {moto['fecha_ingreso']}")
                    print(f"Problema: {moto['problema']}")

            return moto

    if mostrar:
        print("La placa no se encuentra registrada")

    return None
