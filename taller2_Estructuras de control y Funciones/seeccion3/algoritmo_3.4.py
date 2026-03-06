def tabla_multiplicar():
    while True:
        numero = int(input("Ingresa un número para su tabla de multiplicar: "))

        tabla = [f"{numero} x {i} = {numero * i}" for i in range(1, 11)]

        print(f"\n=== Tabla del {numero} ===")
        for linea in tabla:
            print(linea)

        continuar = input("\n¿Deseas generar otra tabla? (s/n): ").strip().lower()
        if continuar != "s":
            print("Saliendo...")
            break

tabla_multiplicar() 
