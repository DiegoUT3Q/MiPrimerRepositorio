nombre = input("Ingresa tu nombre: ")
while True:
    try:
        edad = int(input("Ingresa tu edad: "))
        break
    except ValueError:
        print("Edad debe ser un número.")
print(f"Hola {nombre}, tienes {edad} años.")