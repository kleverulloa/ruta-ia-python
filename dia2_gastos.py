gastos = [12.50, 45.00, 8.2, 23.00, 15.08]
total = 0
gasto_maximo = 0
for gasto in gastos:
    total += gasto
    if gasto > gasto_maximo:
        gasto_maximo = gasto
promedio = total / len(gastos)
print(f"Total de gastos: {total}")
print(f"Gasto máximo: {gasto_maximo}")
print(f"Promedio de gastos: {promedio:.2f}€")
precios = {
    "cafe": 1.50,
    "menu": 12.00,
    "bocadillo": 4.50,
    "agua": 1.20,
    "refresco": 2.20}

producto =  input("¿Qué producto buscas? ").lower()
if producto in precios:
    print(f"El precio de {producto} es: {precios[producto]}€")  
else:   
    print(f"Lo siento, no tenemos información sobre el producto '{producto}'.")
