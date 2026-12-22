import requests
import json
import os
from datetime import datetime

ARCHIVO_CLIMA = "clima_historial.json"


def obtener_coordenadas(ciudad):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={ciudad}&count=1&language=es"
    respuesta = requests.get(url)
    if respuesta.status_code == 200:
        datos = respuesta.json()
        if "results" in datos and len(datos["results"]) > 0:
            resultado = datos["results"][0]
            return resultado["name"], resultado["country"], resultado["latitude"], resultado["longitude"]
    return None


def consultar_clima(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    respuesta = requests.get(url)
    if respuesta.status_code == 200:
        return respuesta.json()["current_weather"]
    return None


def guardar_consulta(registro):
    historial = []
    if os.path.exists(ARCHIVO_CLIMA):
        with open(ARCHIVO_CLIMA, "r", encoding="utf-8") as archivo:
            historial = json.load(archivo)
    historial.append(registro)
    with open(ARCHIVO_CLIMA, "w", encoding="utf-8") as archivo:
        json.dump(historial, archivo, indent=4, ensure_ascii=False)
def mostrar_resumen_clima():
    if not os.path.exists(ARCHIVO_CLIMA):
        print("Aún no hay consultas de clima guardadas.")
        return
    with open(ARCHIVO_CLIMA, "r", encoding="utf-8") as archivo:
        historial = json.load(archivo)
    if not historial:
        print("El historial está vacío.")
        return

    mas_calida = max(historial, key=lambda x: x["temperatura"])
    mas_fria = min(historial, key=lambda x: x["temperatura"])

    print("\n--- Resumen de consultas ---")
    print(f"Total de consultas: {len(historial)}")
    print(f"Más cálida: {mas_calida['ciudad']} ({mas_calida['temperatura']} °C)")
    print(f"Más fría: {mas_fria['ciudad']} ({mas_fria['temperatura']} °C)")

print("--- Consultor de Clima Pro (2 APIs + JSON) ---")
print("(Escribe 'salir' para terminar)")

while True:
    ciudad_input = input("\n¿De qué ciudad quieres ver el clima? ")
    if ciudad_input.lower() == "salir":
        mostrar_resumen_clima()
        print("¡Hasta pronto!")
        break

    info = obtener_coordenadas(ciudad_input)
    if not info:
        print(f"No se encontró la ciudad '{ciudad_input}'.")
        continue

    nombre, pais, lat, lon = info
    clima = consultar_clima(lat, lon)

    if clima:
        ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n--- {nombre}, {pais} ---")
        print(f"Temperatura: {clima['temperature']} °C")
        print(f"Viento: {clima['windspeed']} km/h")

        guardar_consulta({
            "ciudad": nombre,
            "pais": pais,
            "temperatura": clima["temperature"],
            "viento_kmh": clima["windspeed"],
            "fecha_consulta": ahora
        })
        print(f"-> Guardado en {ARCHIVO_CLIMA}")
    else:
        print("Error al obtener el clima.")