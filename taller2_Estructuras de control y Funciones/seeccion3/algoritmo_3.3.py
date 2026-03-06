def busqueda_nombres():
    nombres = ["Ana", "Carlos", "María", "Juan", "Lucía", "Pedro", "Sofia", "Diego"]

    print(f"Lista de nombres: {nombres}")
    buscar = input("Ingresa el nombre a buscar: ").strip()

    posiciones = [i + 1 for i, nombre in enumerate(nombres) if nombre.lower() == buscar.lower()]

    if posiciones:
        print(f"'{buscar}' encontrado en la posición(es): {posiciones}")
    else:
        print(f"'{buscar}' no se encuentra en la lista.")

busqueda_nombres()