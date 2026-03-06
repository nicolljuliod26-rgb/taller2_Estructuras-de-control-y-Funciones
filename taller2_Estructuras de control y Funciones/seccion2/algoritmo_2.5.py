def simulador_descuentos():
    descuentos = {
        "A": 0.20,
        "B": 0.15,
        "C": 0.10,
    }

    categoria = input("Ingresa tu categoría (A, B, C): ").strip().upper()
    monto = float(input("Ingresa el monto de compra: $"))

    porcentaje = descuentos.get(categoria, 0)
    ahorro = monto * porcentaje
    total = monto - ahorro

    if porcentaje == 0:
        print(f"Categoría '{categoria}' no tiene descuento.")
    else:
        print(f"Descuento aplicado: {int(porcentaje * 100)}%")

    print(f"Cantidad ahorrada: ${ahorro:.2f}")
    print(f"Monto final a pagar: ${total:.2f}")

simulador_descuentos()