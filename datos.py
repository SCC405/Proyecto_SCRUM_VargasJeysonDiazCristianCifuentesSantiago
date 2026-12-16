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