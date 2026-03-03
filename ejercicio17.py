# Kilómetros a pagar

km = float(input("¿Cuántos kilómetros recorrió?: "))
tiempo = float(input("Dame el tiempo recorrido en minutos: "))

if tiempo < 10:
    print("El valor a pagar es $5.000")
else:
    total = 800*km 
    print("El valor a pagar es: $", total)

