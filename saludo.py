nombre = input("Ingresa tu nombre: ")
while True:
    try:
        edad = int(input("Ingresa tu edad: "))
        break
    except ValueError:
        print("Edad debe ser un número.")
print("="*30)
print(f"  Hola {nombre}, bienvenido!")
print(f"  Tienes {edad} años.")
print("="*30)