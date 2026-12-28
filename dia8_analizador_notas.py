import os
from dotenv import load_dotenv
from google import genai

# 1. Cargar la clave secreta desde .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
cliente = genai.Client(api_key=api_key)

# 2. Leer tu archivo notas.txt desde el disco
ARCHIVO_NOTAS = "notas.txt"

try:
    with open(ARCHIVO_NOTAS, "r", encoding="utf-8") as archivo:
        contenido_notas = archivo.read()
except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{ARCHIVO_NOTAS}'.")
    exit()

print("--- Analizador de Notas con IA (Gemini) ---")
print(f"Archivo cargado: {ARCHIVO_NOTAS}")
print("(Escribe 'salir' para terminar)")

# 3. Bucle para preguntar sobre tus notas
while True:
    pregunta = input("\n¿Qué quieres preguntar sobre tus notas? ")
    if pregunta.lower() == "salir":
        print("¡Hasta pronto!")
        break

    # Aquí construimos el prompt uniendo reglas + datos + pregunta
    prompt = f"""
Eres un asistente útil y preciso.
Responde a la pregunta del usuario basándote ÚNICAMENTE en las siguientes notas.
Si la respuesta no está en las notas, di claramente: "Esa información no aparece en tus notas."

NOTAS:
{contenido_notas}

PREGUNTA DEL USUARIO:
{pregunta}
"""

    respuesta = cliente.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    print("\n--- Respuesta ---")
    print(respuesta.text)
    print(f"(Tokens usados: {respuesta.usage_metadata.total_token_count})")