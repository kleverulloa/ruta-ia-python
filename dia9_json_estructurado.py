import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

# 1. Cargar clave API
load_dotenv()
cliente = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Definir el MOLDE exacto que la IA está obligada a respetar
class NotaEstudio(BaseModel):
    dia: str
    tema: str
    resumen_corto: str

class ListaNotas(BaseModel):
    notas: list[NotaEstudio]

# 3. Leer tus notas reales desde notas.txt
with open("notas.txt", "r", encoding="utf-8") as archivo:
    contenido_notas = archivo.read()

print("Extrayendo datos estructurados de notas.txt...")

# 4. Pedir a Gemini que rellene el molde en JSON puro
respuesta = cliente.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"Extrae todas las actividades de estudio de estas notas:\n\n{contenido_notas}",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=ListaNotas,
    ),
)

# 5. Convertir el texto JSON en un diccionario real de Python
datos = json.loads(respuesta.text)

print("\n--- JSON puro devuelto por Gemini ---")
print(json.dumps(datos, indent=2, ensure_ascii=False))

# 6. Guardarlo en un archivo JSON real
with open("notas_estructuradas.json", "w", encoding="utf-8") as salida:
    json.dump(datos, salida, indent=2, ensure_ascii=False)

print("\n-> Guardado en notas_estructuradas.json")
print(f"(Tokens usados: {respuesta.usage_metadata.total_token_count})")