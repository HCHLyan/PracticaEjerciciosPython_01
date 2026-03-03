# Impuestos

sueldo = float(input("¿De cuánto es tu sueldo mensual?: "))

if 1500000 < sueldo <= 3000000:
    print("Pagarás el 5% de impuestos, tu sueldo neto es de: " , (sueldo * 0.95))
elif sueldo > 3000000:
    print("Pagarás el 10% de impuestos, tu sueldo neto es de: " , (sueldo * 0.90))
else:
    print("No pagas impuestos, tu saldo neto es de: " , sueldo)