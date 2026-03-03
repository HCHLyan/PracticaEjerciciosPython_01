# Temperatura

temperatura = float(input("Dame la temperatura en grados celcius: "))

if temperatura < 15:
    print(temperatura , "°C. Hace frío")
elif temperatura > 28:
    print(temperatura , "°C. Hace calor")
else: print(temperatura , "°C. El clima es agradable")
