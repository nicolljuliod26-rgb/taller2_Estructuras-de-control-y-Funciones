def validar_contrasena():
    contrasena = input("Ingresa tu contraseña: ")
    especiales = list("!@#$%^&*")

    criterios = [
        (len(contrasena) >= 8,             "Debe tener al menos 8 caracteres"),
        (any(c.isupper() for c in contrasena), "Debe tener al menos una mayúscula"),
        (any(c.isdigit() for c in contrasena), "Debe tener al menos un número"),
        (any(c in especiales for c in contrasena), "Debe tener un carácter especial (!@#$%^&*)"),
    ]

    errores = [mensaje for cumple, mensaje in criterios if not cumple]

    if errores:
        print("Contraseña débil. Criterios no cumplidos:")
        for e in errores:
            print(f"- {e}")
    else:
        print("Contraseña segura y válida")

validar_contrasena()