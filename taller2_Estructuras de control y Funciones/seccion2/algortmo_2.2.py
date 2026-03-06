def menu_basico():
    opciones = {
        "1": ("Saludar",     lambda: print("Hola, bienvenido!")),
        "2": ("Despedirse",  lambda: print("Hasta luego, que te vaya bien!")),
        "3": ("Salir",       None),
    }

    while True:
        print("\n=== Menú ===")
        for clave, (nombre, _) in opciones.items():
            print(f"{clave}. {nombre}")

        opcion = input("Selecciona una opción: ")

        if opcion not in opciones:
            print("Opción no válida.")
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            nombre, accion = opciones[opcion]
            accion()

menu_basico()