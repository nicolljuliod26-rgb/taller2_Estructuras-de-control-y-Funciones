def sumar(a, b): return a + b
def restar(a, b): return a - b
def multiplicar(a, b): return a * b
def dividir(a, b):
    if b == 0: return "Error: división entre cero."
    return a / b

while True:
    print("\n1. Sumar  2. Restar  3. Multiplicar  4. Dividir  5. Salir")
    opcion = input("Elige: ")
    if opcion == "5": break
    elif opcion in ["1","2","3","4"]:
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        if opcion == "1": print(sumar(a, b))
        elif opcion == "2": print(restar(a, b))
        elif opcion == "3": print(multiplicar(a, b))
        elif opcion == "4": print(dividir(a, b))
    else: print("Opción inválida.")