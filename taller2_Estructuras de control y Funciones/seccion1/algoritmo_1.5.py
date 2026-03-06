def convertidor_unidades():
    conversiones = {
        "1": ("Celsius a Fahrenheit",  lambda x: x * 9/5 + 32,    "°C", "°F"),
        "2": ("Kilómetros a millas",   lambda x: x * 0.621371,     "km", "millas"),
        "3": ("Kilogramos a libras",   lambda x: x * 2.20462,      "kg", "libras"),
    }

    print("=== Convertidor de unidades ===")
    for clave, (nombre, _, u_entrada, u_salida) in conversiones.items():
        print(f"{clave}. {nombre}")

    opcion = input("Selecciona una opción: ")

    if opcion not in conversiones:
        print("Opción no válida.")
        return

    nombre, formula, u_entrada, u_salida = conversiones[opcion]
    valor = float(input(f"Ingresa el valor en {u_entrada}: "))
    resultado = formula(valor)
    print(f"Resultado: {valor} {u_entrada} = {resultado:.2f} {u_salida}")

convertidor_unidades()