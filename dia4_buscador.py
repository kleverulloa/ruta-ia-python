def buscar_en_archivo(nombre_archivo, palabra_clave):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{nombre_archivo}'.")
        return

    encontrado = False
    for numero, linea in enumerate(lineas, start=1):
        if palabra_clave.lower() in linea.lower():
            print(f"Línea {numero}: {linea.strip()}")
            encontrado = True

    if not encontrado:
        print(f"No se encontró la palabra '{palabra_clave}'.")

# Bucle interactivo
print("--- Buscador de Documentos v2.0 ---")
print("(Escribe 'salir' para terminar)")

while True:
    palabra = input("\n¿Qué palabra quieres buscar en notas.txt? ")
    if palabra.lower() == "salir":
        print("¡Hasta pronto!")
        break
    buscar_en_archivo("notas.txt", palabra)