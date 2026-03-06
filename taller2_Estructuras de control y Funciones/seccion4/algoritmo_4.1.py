lista = []

def agregar(producto):
    lista.append(producto)
    print(f"{producto} agregado")

def eliminar(producto):
    if producto in lista:
        lista.remove(producto)
        print(f"{producto} eliminado")
    else:
        print("Producto no encontrado")

def mostrar():
    print("Lista:", lista)

agregar("leche")
agregar("pan")
mostrar()
eliminar("pan")
mostrar()