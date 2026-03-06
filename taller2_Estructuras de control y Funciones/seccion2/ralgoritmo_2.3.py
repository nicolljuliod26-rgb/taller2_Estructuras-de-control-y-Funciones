def calculadora_menu():
    operaciones = {
        "1": ("Suma",           lambda a, b: a + b),
        "2": ("Resta",          lambda a, b: a - b),
        "3": ("Multiplicación", lambda a, b: a * b),
        "4": ("División",       lambda a, b: a / b if b != 0 else None),
        "5": ("Salir",          None),
    }

    # Mapeo de nombres alternativos a claves
    alias = {nombre.lower(): clave for clave, (nombre, _) in operaciones.items()}

    while True:
        print("\n=== Calculadora ===")
        for clave, (nombre, _) in operaciones.items():
            print(f"{clave}. {nombre}")

        opcion = input("Selecciona una operación: ").strip()

        # Si escribe el nombre en vez del número, lo convierte
        if opcion.lower() in alias:
            opcion = alias[opcion.lower()]

        if opcion not in operaciones:
            print("Opción no válida.")
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            nombre, formula = operaciones[opcion]
            a = float(input("Ingresa el primer número: "))
            b = float(input("Ingresa el segundo número: "))
            resultado = formula(a, b)
            if resultado is None:
                print("Error: no se puede dividir entre cero.")
            else:
                print(f"Resultado: {resultado}")

calculadora_menu()