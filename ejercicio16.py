# Notas habilitación

nota1 = int(input("Dame la primera nota: "))
nota2 = int(input("Dame la segunda nota: "))
nota3 = int(input("Dame la tercera nota: "))

promedio = (nota1 + nota2 + nota3) / 3

if promedio < 55:
    print("Reprobaste")
elif 55 < promedio < 59:
    print("Va a habilitación")
else: 
    print("Aprobaste")