def generador_pares():
    n = int(input("Ingresa un número entero positivo N: "))

    if n < 1:
        print("El número debe ser positivo.")
        return

    pares = [num for num in range(1, n + 1) if num % 2 == 0]
    print(f"Números pares del 1 al {n}: {pares}")

generador_pares()