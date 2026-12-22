import json
import os

ARCHIVO_HISTORIAL = "historial.json"


def cargar_historial():
    if os.path.exists(ARCHIVO_HISTORIAL):
        with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    return []


def guardar_en_json(palabra, linea, nombre_archivo):
    historial = cargar_historial()
    historial.append({
        "palabra": palabra,
        "linea": linea,
        "archivo": nombre_archivo
    })
    with open(ARCHIVO_HISTORIAL, "w", encoding="utf-8") as archivo:
        json.dump(historial, archivo, indent=4, ensure_ascii=False)


def buscar_y_registrar(nombre_archivo, palabra_clave):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
    except FileNotFoundError:
        print(f"Error: No se encontró '{nombre_archivo}'.")
        return

    encontrado = False
    for numero, linea in enumerate(lineas, start=1):
        if palabra_clave.lower() in linea.lower():
            print(f"Línea {numero}: {linea.strip()}")
            guardar_en_json(palabra_clave, numero, nombre_archivo)
            encontrado = True

    if encontrado:
        print(f"-> Guardado en {ARCHIVO_HISTORIAL}")
    else:
        print(f"No se encontró '{palabra_clave}'.")


print("--- Buscador v4.0 (con memoria JSON) ---")
print("(Escribe 'salir' para terminar)")

while True:
    palabra = input("\n¿Qué palabra quieres buscar en notas.txt? ")
    if palabra.lower() == "salir":
        print("¡Hasta pronto!")
        break
    buscar_y_registrar("notas.txt", palabra)