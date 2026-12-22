def buscar_en_archivo(nombre_archivo, palabra_clave):
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        lineas = archivo.readlines()
        encontrado=False
        for numero_linea, linea in enumerate(lineas, start=1):
            if palabra_clave.lower() in linea.lower():
                print(f"Línea {numero_linea}: {linea.strip()}")
                encontrado=True
        if not encontrado:
            print(f"La palabra clave '{palabra_clave}' no fue encontrada en el archivo.")
palabra = input("¿Qué palabra quieres buscar en notas.txt? ")
buscar_en_archivo("notas.txt", palabra)