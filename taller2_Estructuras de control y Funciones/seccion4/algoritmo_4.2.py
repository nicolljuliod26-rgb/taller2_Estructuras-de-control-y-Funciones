contactos = {}

while True:
    print("\n--- Directorio de Contactos ---")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Eliminar contacto")
    print("4. Mostrar todos")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        contactos[nombre] = telefono
        print(f"Contacto '{nombre}' agregado.")

    elif opcion == "2":
        nombre = input("Nombre a buscar: ")
        if nombre in contactos:
            print(f"{nombre}: {contactos[nombre]}")
        else:
            print("Contacto no encontrado.")

    elif opcion == "3":
        nombre = input("Nombre a eliminar: ")
        if nombre in contactos:
            del contactos[nombre]
            print(f"Contacto '{nombre}' eliminado.")
        else:
            print("Contacto no encontrado.")

    elif opcion == "4":
        if contactos:
            print("\nTodos los contactos:")
            for nombre, tel in contactos.items():
                print(f"  {nombre}: {tel}")
        else:
            print("El directorio está vacío.")

    elif opcion == "5":
        print("Saliendo...")
        break

    else:
        print("Opción inválida. Intenta de nuevo.")