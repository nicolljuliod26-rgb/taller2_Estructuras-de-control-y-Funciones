def sistema_calificaciones():
    escala = [
        (range(90, 101), "A"),
        (range(80, 90),  "B"),
        (range(70, 80),  "C"),
        (range(60, 70),  "D"),
        (range(0, 60),   "F"),
    ]

    try:
        nota = int(input("Ingresa la calificación (0-100): "))

        if nota < 0 or nota > 100:
            print("Nota fuera del rango permitido (0-100).")
            return

        letra = next(
            (letra for rango, letra in escala if nota in rango),
            "Inválida"
        )
        print(f"Calificación: {nota} → Letra: {letra}")

    except ValueError:
        print("Por favor ingresa un número entero.")

sistema_calificaciones()