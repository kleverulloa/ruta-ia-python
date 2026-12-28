import numpy as np

# 1. Creamos vectores sencillos a mano para ver la idea:
#    Cada posición representa: [motor/transporte, ruedas, comida, cocina]
autobus   = np.array([0.9, 0.8, 0.0, 0.0])
coche     = np.array([0.9, 0.9, 0.0, 0.0])
bicicleta = np.array([0.2, 0.9, 0.0, 0.0])
paella    = np.array([0.0, 0.0, 0.9, 0.9])

# 2. Fórmula de la similitud del coseno (el corazón de los embeddings y RAG)
def similitud_coseno(v1, v2):
    producto_punto = np.dot(v1, v2)
    norma_v1 = np.linalg.norm(v1)
    norma_v2 = np.linalg.norm(v2)
    return producto_punto / (norma_v1 * norma_v2)

# 3. Comparamos qué tanto se parecen según sus números
print("--- Similitud matemática (0 = nada que ver, 1 = idénticos) ---")
print(f"Autobús vs Coche:     {similitud_coseno(autobus, coche):.4f}")
print(f"Autobús vs Bicicleta: {similitud_coseno(autobus, bicicleta):.4f}")
print(f"Autobús vs Paella:    {similitud_coseno(autobus, paella):.4f}")