# Precio final

precio = float(input("Escribe el precio de tu producto: "))

if precio > 100000:
    print("El precio final de tu producto es: " , (precio * 0.90))
else:
    print(precio)