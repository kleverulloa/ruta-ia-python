## Conceptos de IA, Datos y RAG (Módulos 2, 3 y 4)

* **Grounding (Anclaje de datos):** Atarle las manos a la IA para que responda *solo* usando el texto que tú le das, sin inventarse nada de su memoria (como un examen a libro abierto). Usado en `dia8_analizador_notas.py`.
* **Salidas estructuradas (Pydantic):** Darle un formulario obligatorio a la IA para que responda siempre en **JSON puro** con las casillas exactas que tú defines (`BaseModel`), evitando que el código se rompa. Usado en `dia9_json_estructurado.py`.
* **Tool Calling / Agente de IA:** Darle herramientas (funciones de Python) a la IA para que decida por sí sola cuándo usarlas para interactuar con el mundo real (por ejemplo, consultar el clima en vivo). Usado en `dia9_agente_clima.py`.
* **NumPy y Vectores:** **NumPy** es la calculadora ultrarrápida de Python para trabajar con listas de números. Un **vector** es una lista de números que describe las características de una palabra o cosa. Usado en `dia10_vectores.py`.
* **Similitud del coseno:** Fórmula matemática que mide qué tanto se parecen dos vectores: cerca de **`1.0`** son casi idénticos; cerca de **`0.0`** no tienen nada que ver.
* **Pandas y DataFrame:** **Pandas** es el "Excel en esteroides" de Python para leer, limpiar y analizar datos. Un **DataFrame** es la tabla con filas y columnas que crea Pandas en memoria (y que puedes exportar a `.csv`). Usado en `dia10_pandas_notas.py`.
* **Embedding:** La "huella digital numérica" de un texto. Un modelo de IA (`gemini-embedding-001`) convierte una frase en una lista de números (en tu caso, **3072 números**) que capturan *su significado*. Usado en `dia11_embeddings.py`.
* **RAG (*Retrieval-Augmented Generation*):** Significa **"buscar primero, responder después"**:
  1. **R (Recuperar):** Usa *embeddings* y *similitud del coseno* para encontrar solo los trozos más parecidos a la pregunta.
  2. **A (Aumentar):** Mete esos trozos en el *prompt* con reglas de *grounding*.
  3. **G (Generar):** La IA lee solo esos trozos y redacta la respuesta final.
  * Usado en `dia12_rag_basico.py`.