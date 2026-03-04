# Ancho y largo

ancho = int(input("Escribe el ancho del cuarto en metros: "))
largo = int(input("Escribe el largo del cuarto en metros: "))

area = (ancho * largo) / 2

if 12 <= area <= 20:
    print(area , "m² es mediano")
elif area > 20:
    print(area, "m² es grande")
else:
    print(area, "m² es pequeño")