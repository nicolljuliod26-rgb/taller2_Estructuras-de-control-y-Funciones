def eliminar_duplicados():
    numeros = []

    print("Ingresa 10 números (pueden repetirse):")
    for i in range(1, 11):
        num = int(input(f"Número {i}: "))
        numeros.append(num)

    sin_duplicados = []
    for num in numeros:
        if num not in sin_duplicados:
            sin_duplicados.append(num)

    print(f"\nLista original:       {numeros}")
    print(f"Lista sin duplicados: {sin_duplicados}")

eliminar_duplicados()


