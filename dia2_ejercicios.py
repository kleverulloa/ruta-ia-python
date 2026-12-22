automatizar = ["calendario", "correo electronico", "gastos"]

for proyecto in automatizar:
    print(f"Quiero automatizar: {proyecto}")
temperatura = float(input("¿Qué temperatura hace hoy en grados? "))
if temperatura < 10:
    print("Hace frío")
elif temperatura <= 25:
    print("Clima templado")
else:
    print("Hace calor")