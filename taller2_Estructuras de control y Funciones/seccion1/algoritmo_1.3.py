def validar_correo():
    correo = input("Ingresa tu correo electrónico: ")

    if "@" not in correo:
        print("Correo inválido: falta el símbolo '@'")
        return
    
    arroba_pos = correo.index("@")
    
    # El punto debe estar después del @
    dominio = correo[arroba_pos:]
    if "." not in dominio:
        print("Correo inválido: falta el punto '.' en el dominio")
        return
    
    # Verificar posiciones válidas
    if arroba_pos == 0:
        print("Correo inválido: no hay texto antes del '@'")
        return
    
    punto_pos = correo.rindex(".")
    if punto_pos < arroba_pos or punto_pos == len(correo) - 1:
        print("Correo inválido: el punto está en posición incorrecta")
        return
    
    print("Correo electrónico válido ✓")

validar_correo()