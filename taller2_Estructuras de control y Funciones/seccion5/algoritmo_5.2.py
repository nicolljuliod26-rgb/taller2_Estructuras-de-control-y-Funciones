def calcular_promedio(lista):
    if len(lista) == 0:
        return "Error: la lista está vacía."
    return sum(lista) / len(lista)

entrada = input("Ingresa números separados por comas: ")
numeros = [float(x.strip()) for x in entrada.split(",")]
print(f"Promedio: {calcular_promedio(numeros)}")