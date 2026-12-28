import os
import numpy as np
from dotenv import load_dotenv
from google import genai

# 1. Cargar clave API
load_dotenv()
cliente = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Tu función matemática de similitud del coseno
def similitud_coseno(v1, v2):
    return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))

# 3. Función para convertir texto en vector (embedding) real
def obtener_embedding(texto: str):
    respuesta = cliente.models.embed_content(
        model="gemini-embedding-001",
        contents=texto,
    )
    return np.array(respuesta.embeddings[0].values)

# 4. Base de conocimiento (aquí luego podrán ir PDFs, notas o manuales)
documentos = [
    "El autobús de la línea Madrid-Toledo sale cada hora desde la estación.",
    "Para hacer una buena paella se necesita arroz, azafrán y buen caldo.",
    "Python utiliza la librería NumPy para realizar cálculos con vectores.",
    "La batería del coche se descargó por dejar las luces encendidas.",
    "El certificado de competencia profesional de transporte requiere un examen teórico.",
]

print("Indexando documentos (creando embeddings de 3072 números)...")
vectores_docs = [obtener_embedding(doc) for doc in documentos]
print(f"-> Índice vectorial listo ({len(documentos)} documentos cargados).\n")

# 5. Bucle interactivo RAG completo
print("--- Sistema RAG desde cero (escribe 'salir' para terminar) ---")
while True:
    pregunta = input("\nHaz tu pregunta: ")
    if pregunta.lower() == "salir":
        print("¡Hasta pronto!")
        break

    # PASO R (Retrieval): Buscar los 2 documentos más parecidos por significado
    vec_pregunta = obtener_embedding(pregunta)
    puntuaciones = []
    for doc, vec_doc in zip(documentos, vectores_docs):
        nota = similitud_coseno(vec_pregunta, vec_doc)
        puntuaciones.append((nota, doc))

    puntuaciones.sort(reverse=True, key=lambda x: x[0])
    top_docs = puntuaciones[:2]  # Nos quedamos solo con los 2 mejores

    print("\n[RAG - Documentos recuperados]:")
    contexto = ""
    for nota, doc in top_docs:
        print(f"  * [{nota:.4f}] {doc}")
        contexto += f"- {doc}\n"

    # PASO A (Augmented): Armar el prompt solo con el contexto recuperado
    prompt_rag = f"""
Responde a la pregunta del usuario basándote ÚNICAMENTE en los siguientes fragmentos de información.
Si la respuesta no está en los fragmentos, di: "No tengo suficiente información en mi base de conocimiento."

FRAGMENTOS RECUPERADOS:
{contexto}

PREGUNTA:
{pregunta}
"""

    # PASO G (Generation): Gemini redacta la respuesta final
    try:
        respuesta = cliente.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt_rag,
        )
        print("\n--- Respuesta RAG ---")
        print(respuesta.text)
        print(f"(Tokens usados: {respuesta.usage_metadata.total_token_count})")
    except Exception as e:
        print(f"\nError temporal del servidor: {e}. Intenta de nuevo.")