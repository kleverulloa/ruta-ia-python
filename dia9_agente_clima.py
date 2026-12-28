import os
import requests
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Cargar clave API
load_dotenv()
cliente = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Definir la HERRAMIENTA (Tool) real en Python que usará el agente
def obtener_clima_actual(ciudad: str) -> dict:
    """Consulta la temperatura y el viento actuales de cualquier ciudad usando Open-Meteo."""
    print(f"\n[Agente ejecutando herramienta] -> Consultando API de clima para: {ciudad}...")
    url_geo = f"https://geocoding-api.open-meteo.com/v1/search?name={ciudad}&count=1&language=es"
    res_geo = requests.get(url_geo).json()

    if "results" not in res_geo:
        return {"error": f"No se encontró la ciudad '{ciudad}'."}

    lugar = res_geo["results"][0]
    lat, lon = lugar["latitude"], lugar["longitude"]
    nombre_completo = f"{lugar['name']}, {lugar.get('country', '')}"

    url_clima = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    res_clima = requests.get(url_clima).json()
    clima = res_clima["current_weather"]

    return {
        "ciudad": nombre_completo,
        "temperatura_c": clima["temperature"],
        "viento_kmh": clima["windspeed"],
    }

# 3. Darle la herramienta al agente mediante GenerateContentConfig
config_agente = types.GenerateContentConfig(
    tools=[obtener_clima_actual],
    system_instruction="Eres un asistente útil. Si te preguntan por el clima, usa la herramienta obtener_clima_actual.",
)

print("--- Agente de IA con Tool Calling (Clima en vivo) ---")
print("(Escribe 'salir' para terminar)")

while True:
    pregunta = input("\nPregúntale al agente: ")
    if pregunta.lower() == "salir":
        print("¡Hasta pronto!")
        break

    # El SDK de Google gestiona el bucle del agente:
    # Gemini pide ejecutar la función -> Python la corre -> Gemini recibe el JSON -> responde
    try:
        respuesta = cliente.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=pregunta,
            config=config_agente,
        )
        print("\n--- Respuesta del Agente ---")
        print(respuesta.text)
        print(f"(Tokens totales: {respuesta.usage_metadata.total_token_count})")
    except Exception as e:
        print(f"\nError temporal del servidor: {e}. Intenta de nuevo en unos segundos.")