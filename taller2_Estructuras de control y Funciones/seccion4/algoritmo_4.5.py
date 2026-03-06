lista1 = input("Lista 1 (separada por comas): ").split(",")
lista2 = input("Lista 2 (separada por comas): ").split(",")

comunes = []
unicos1 = []
unicos2 = []

for e in lista1:
    if e in lista2 and e not in comunes:
        comunes.append(e)

for e in lista1:
    if e not in lista2:
        unicos1.append(e)

for e in lista2:
    if e not in lista1:
        unicos2.append(e)

print("Comunes:", comunes)
print("Únicos lista 1:", unicos1)
print("Únicos lista 2:", unicos2)