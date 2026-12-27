import os
from dotenv import load_dotenv
from google import genai

# 1. Cargamos las variables del archivo .env a la memoria
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 2. Creamos el cliente oficial de Gemini
cliente = genai.Client(api_key=api_key)

# 3. Preparamos el mensaje (prompt)
pregunta = "Explica en 2 frases sencillas qué es un token en inteligencia artificial."

print("Enviando petición a Gemini...")
respuesta = cliente.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=pregunta,
)

# 4. Mostramos la respuesta de texto
print("\n--- Respuesta de la IA ---")
print(respuesta.text)

# 5. Abrimos el capó: inspeccionamos el uso de tokens real
print("\n--- Radiografía interna (Tokens) ---")
uso = respuesta.usage_metadata
print(f"Tokens de entrada (tu pregunta): {uso.prompt_token_count}")
print(f"Tokens de salida (la respuesta): {uso.candidates_token_count}")
print(f"Total de tokens procesados:      {uso.total_token_count}")