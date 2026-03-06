def acumulador():
    numeros = []

    print("Ingresa números para sumar (0 para terminar):")

    while True:
        num = float(input("Número: "))
        if num == 0:
            break
        numeros.append(num)

    total = sum(numeros)
    print(f"Números ingresados: {numeros}")
    print(f"Suma total: {total}")

acumulador()