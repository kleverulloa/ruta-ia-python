import json
import pandas as pd

# 1. Leer tu archivo JSON real generado por Gemini
with open("notas_estructuradas.json", "r", encoding="utf-8") as f:
    datos = json.load(f)

# 2. Convertir la lista de notas en un DataFrame (tabla de pandas)
df = pd.DataFrame(datos["notas"])

print("--- Tabla de notas (DataFrame) ---")
print(df)

print("\n--- Resumen rápido ---")
print(f"Total de registros: {len(df)}")
print(f"Columnas disponibles: {list(df.columns)}")
print("\nConteo por día:")
print(df["dia"].value_counts())

# 3. Exportar la tabla a un archivo CSV (compatible con Excel)
df.to_csv("notas_tabla.csv", index=False, encoding="utf-8")
print("\n-> Exportado con éxito a notas_tabla.csv")