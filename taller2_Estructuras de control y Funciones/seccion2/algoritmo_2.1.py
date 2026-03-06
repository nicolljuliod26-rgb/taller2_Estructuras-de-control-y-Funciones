def clasificar_edad():
    categorias = [
        (range(0, 13),   "Niño"),
        (range(13, 18),  "Adolescente"),
        (range(18, 65),  "Adulto"),
        (range(65, 151), "Adulto mayor"),
    ]

    edad = int(input("Ingresa la edad de la persona: "))

    categoria = next(
        (nombre for rango, nombre in categorias if edad in rango),
        "Edad no válida"
    )

    print(f"Categoría: {categoria}")

clasificar_edad()