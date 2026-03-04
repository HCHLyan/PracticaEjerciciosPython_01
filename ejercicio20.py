# estrato

edad = int(input("¿Cuál es tu edad?: "))
estrato = int(input("¿Cuál es tu estrato?: "))

if 1 <= estrato <= 3 or 18 <= edad <= 25:
    print("Aplica para el subsidio")
else:
    print("No aplica")