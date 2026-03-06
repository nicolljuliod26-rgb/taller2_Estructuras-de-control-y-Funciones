def saludar(nombre, hora):
    if 5 <= hora <= 12:
        periodo = "Buenos días"
    elif 13 <= hora <= 19:
        periodo = "Buenas tardes"
    else:
        periodo = "Buenas noches"
    print(f"{periodo}, {nombre}!")

nombre = input("¿Cuál es tu nombre? ")
hora = int(input("¿Qué hora es? (0-23): "))
saludar(nombre, hora)