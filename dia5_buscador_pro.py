def buscar_en_archivo(nombre_archivo, palabra_clave):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{nombre_archivo}'.")
        return []

    coincidencias = []
    for numero, linea in enumerate(lineas, start=1):
        if palabra_clave.lower() in linea.lower():
            resultado = f"Línea {numero}: {linea.strip()}"
            print(resultado)
            coincidencias.append(resultado)

    if not coincidencias:
        print(f"No se encontró la palabra '{palabra_clave}'.")

    return coincidencias


def guardar_resultados(palabra_clave, coincidencias):
    if not coincidencias:
        return
    with open("resultados.txt", "a", encoding="utf-8") as salida:
        salida.write(f"\n=== Búsqueda: '{palabra_clave}' ===\n")
        for item in coincidencias:
            salida.write(item + "\n")
    print(f"-> {len(coincidencias)} resultado(s) guardado(s) en resultados.txt")


print("--- Buscador de Documentos v3.0 (con guardado) ---")
print("(Escribe 'salir' para terminar)")

while True:
    palabra = input("\n¿Qué palabra quieres buscar en notas.txt? ")
    if palabra.lower() == "salir":
        print("¡Hasta pronto!")
        break
    encontrados = buscar_en_archivo("notas.txt", palabra)
    guardar_resultados(palabra, encontrados)