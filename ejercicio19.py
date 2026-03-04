# Acceso

usuario = input("Escribe el usuario: ")
contraseña = input("Escribe la contraseña: ")

if usuario == "admin" and contraseña == "1234":
    print("Acceso concedido")
else: 
    print("Acceso denegado")