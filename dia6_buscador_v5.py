import json
import os
from datetime import datetime
from collections import Counter

ARCHIVO_HISTORIAL = "historial.json"


def cargar_historial():
    if os.path.exists(ARCHIVO_HISTORIAL):
        with open(ARCHIVO_HISTORIAL, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    return []


def guardar_en_json(palabra, linea, nombre_archivo):
    historial = cargar_historial()
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    historial.append({
        "palabra": palabra,
        "linea": linea,
        "archivo": nombre_archivo,
        "fecha": ahora
    })
    with open(ARCHIVO_HISTORIAL, "w", encoding="utf-8") as archivo:
        json.dump(historial, archivo, indent=4, ensure_ascii=False)


def mostrar_estadisticas():
    historial = cargar_historial()
    if not historial:
        print("Aún no hay búsquedas registradas.")
        return

    palabras = [item["palabra"].lower() for item in historial]
    conteo = Counter(palabras)
    mas_buscada, veces = conteo.most_common(1)[0]

    print("\n--- Estadísticas de uso ---")
    print(f"Total de búsquedas registradas: {len(historial)}")
    print(f"Palabra más buscada: '{mas_buscada}' ({veces} veces)")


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
        print(f"-> Guardado con fecha y hora en {ARCHIVO_HISTORIAL}")
    else:
        print(f"No se encontró '{palabra_clave}'.")


print("--- Buscador v5.0 (Fecha, hora y estadísticas) ---")
print("(Escribe 'salir' para ver estadísticas y terminar)")

while True:
    palabra = input("\n¿Qué palabra quieres buscar en notas.txt? ")
    if palabra.lower() == "salir":
        mostrar_estadisticas()
        print("¡Hasta pronto!")
        break
    buscar_y_registrar("notas.txt", palabra)