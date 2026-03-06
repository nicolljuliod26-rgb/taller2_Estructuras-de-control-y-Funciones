inventario = []

while True:
    print("\n--- Gestor de Inventario ---")
    print("1. Agregar producto")
    print("2. Actualizar precio")
    print("3. Mostrar inventario")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))
        inventario.append({"nombre": nombre, "precio": precio, "stock": stock})
        print(f"Producto '{nombre}' agregado.")

    elif opcion == "2":
        nombre = input("Nombre del producto a actualizar: ")
        encontrado = False
        for producto in inventario:
            if producto["nombre"] == nombre:
                nuevo_precio = float(input("Nuevo precio: "))
                producto["precio"] = nuevo_precio
                print(f"Precio actualizado.")
                encontrado = True
                break
        if not encontrado:
            print("Producto no encontrado.")

    elif opcion == "3":
        if inventario:
            for p in inventario:
                print(f"{p['nombre']} - Precio: {p['precio']} - Stock: {p['stock']}")
        else:
            print("El inventario está vacío.")

    elif opcion == "4":
        break

    else:
        print("Opción inválida.")