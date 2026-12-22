import json

# 1. Creamos un registro estructurado (como los que devuelve una API de IA)
registro_busquedas = [
    {"palabra": "vector", "linea": 3, "archivo": "notas.txt"},
    {"palabra": "python", "linea": 1, "archivo": "notas.txt"}
]

# 2. Guardar la lista de diccionarios en un archivo .json
with open("historial.json", "w", encoding="utf-8") as archivo:
    json.dump(registro_busquedas, archivo, indent=4, ensure_ascii=False)

print("Archivo 'historial.json' creado con éxito.")

# 3. Volver a leer el archivo .json desde Python
with open("historial.json", "r", encoding="utf-8") as archivo:
    datos_cargados = json.load(archivo)

print("\n--- Datos leídos desde JSON ---")
for item in datos_cargados:
    print(f"Buscaste '{item['palabra']}' -> encontrada en la línea {item['linea']}")