import os
import numpy as np
from dotenv import load_dotenv
from google import genai

# 1. Cargar clave API
load_dotenv()
cliente = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Tu misma función de similitud del coseno de dia10_vectores.py
def similitud_coseno(v1, v2):
    return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))

# 3. Función para convertir cualquier texto en un vector (embedding) real usando Gemini
def obtener_embedding(texto: str):
    respuesta = cliente.models.embed_content(
        model="gemini-embedding-001",
        contents=texto,
    )
    return np.array(respuesta.embeddings[0].values)

# 4. Pequeña "base de conocimiento" de ejemplo
documentos = [
    "El autobús de la línea Madrid-Toledo sale cada hora desde la estación.",
    "Para hacer una buena paella se necesita arroz, azafrán y buen caldo.",
    "Python utiliza la librería NumPy para realizar cálculos con vectores.",
    "La batería del coche se descargó por dejar las luces encendidas.",
]

print("Generando embeddings reales para los documentos...")
vectores_docs = [obtener_embedding(doc) for doc in documentos]

# 5. Mostramos cuántos números tiene por dentro un embedding real
print(f"-> Listo. Cada frase ahora es un vector de {len(vectores_docs[0])} números.\n")

# 6. Búsqueda por SIGNIFICADO (fíjate que no usamos las mismas palabras exactas)
consulta = "¿Dónde puedo aprender a programar matemáticas?"
print(f"Pregunta del usuario: '{consulta}'\n")
vector_consulta = obtener_embedding(consulta)

print("--- Resultados ordenados por similitud semántica ---")
resultados = []
for doc, vec_doc in zip(documentos, vectores_docs):
    nota = similitud_coseno(vector_consulta, vec_doc)
    resultados.append((nota, doc))

# Ordenar de mayor a menor parecido
resultados.sort(reverse=True, key=lambda x: x[0])

for nota, doc in resultados:
    print(f"[{nota:.4f}] {doc}")