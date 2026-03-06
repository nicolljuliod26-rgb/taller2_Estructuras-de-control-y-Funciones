entrada = input("Ingresa números separados por comas: ")
numeros = [float(x) for x in entrada.split(",")]

print("Máximo:", max(numeros))
print("Mínimo:", min(numeros))
print("Promedio:", sum(numeros) / len(numeros))
print("Suma total:", sum(numeros))