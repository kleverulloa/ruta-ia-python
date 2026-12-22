import requests

# URL de la API pública de Open-Meteo (coordenadas de Madrid)
url = "https://api.open-meteo.com/v1/forecast?latitude=40.4168&longitude=-3.7038&current_weather=true"

print("Conectando con la API de Open-Meteo...")
respuesta = requests.get(url)

# 200 significa que la petición salió bien
if respuesta.status_code == 200:
    datos = respuesta.json()  # Convertimos el JSON de internet en un diccionario de Python
    clima = datos["current_weather"]

    print("\n--- Clima actual en Madrid (en tiempo real) ---")
    print(f"Temperatura: {clima['temperature']} °C")
    print(f"Velocidad del viento: {clima['windspeed']} km/h")
    print(f"Hora de medición: {clima['time']}")
else:
    print(f"Error al conectar con la API. Código: {respuesta.status_code}")