def registro_usuario():
    nombre = input("Ingresa tu nombre: ")
    
    while True:
        try:
            edad = int(input("Ingresa tu edad: "))
            if edad > 0:
                break
            else:
                print("La edad debe ser un número positivo.")
        except ValueError:
            print("Por favor ingresa un número válido.")
    
    ciudad = input("Ingresa tu ciudad de residencia: ")
    
    print(f"Hola {nombre}, tienes {edad} años y vives en {ciudad}")

registro_usuario()