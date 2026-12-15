import json
def guardar(datos):
    nom_arch = "datos.json"
    with open(nom_arch, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4)