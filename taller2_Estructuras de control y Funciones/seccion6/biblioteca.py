#lista que almacena todos los libros como diccionarios 

biblioteca = []
contador_id = 1

# ── Funciones principales ──────────────────────

def agregar_libro():
    global contador_id
    titulo = input("Título: ")
    autor = input("Autor: ")
    anio = input("Año de publicación: ")
    if not anio.isdigit() or int(anio) <= 1900:
        print("Error: el año debe ser numérico y mayor a 1900.")
        return
    libro = {
        "id": contador_id,
        "titulo": titulo,
        "autor": autor,
        "anio": int(anio),
        "disponible": True
    }
    biblioteca.append(libro)
    contador_id += 1
    print(f"Libro '{titulo}' agregado con ID {libro['id']}.")

def mostrar_libros():
    if not biblioteca:
        print("No hay libros registrados.")
        return
    for libro in biblioteca:
        estado = "Disponible" if libro["disponible"] else "Prestado"
        print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['autor']}, {libro['anio']}) [{estado}]")

def buscar_libro():
    termino = input("Buscar por título o autor: ").lower()
    resultados = []
    for libro in biblioteca:
        if termino in libro["titulo"].lower() or termino in libro["autor"].lower():
            resultados.append(libro)
    if resultados:
        for libro in resultados:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['autor']}, {libro['anio']}) [{estado}]")
    else:
        print("No se encontraron coincidencias.")

def prestar_libro(id):
    for libro in biblioteca:
        if libro["id"] == id:
            if libro["disponible"]:
                libro["disponible"] = False
                print(f"Libro ID {id} prestado exitosamente.")
            else:
                print("El libro ya está prestado.")
            return
    print("Libro no encontrado.")

def devolver_libro(id):
    for libro in biblioteca:
        if libro["id"] == id:
            libro["disponible"] = True
            print(f"Libro ID {id} devuelto exitosamente.")
            return
    print("Libro no encontrado.")

def eliminar_libro(id):
    for libro in biblioteca:
        if libro["id"] == id:
            if not libro["disponible"]:
                print("No se puede eliminar: el libro está prestado.")
                return
            biblioteca.remove(libro)
            print(f"Libro ID {id} eliminado.")
            return
    print("Libro no encontrado.")

# ── Funciones adicionales ──────────────────────

def libros_por_autor():
    autor = input("Nombre del autor: ").lower()
    resultados = [l for l in biblioteca if autor in l["autor"].lower()]
    if resultados:
        for libro in resultados:
            print(f"ID: {libro['id']} - '{libro['titulo']}' ({libro['anio']})")
    else:
        print("No se encontraron libros de ese autor.")

def estadisticas():
    total = len(biblioteca)
    disponibles = sum(1 for l in biblioteca if l["disponible"])
    prestados = total - disponibles
    print(f"Total de libros:      {total}")
    print(f"Libros disponibles:   {disponibles}")
    print(f"Libros prestados:     {prestados}")

def exportar_a_txt():
    with open("biblioteca.txt", "w") as archivo:
        for libro in biblioteca:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            archivo.write(f"ID: {libro['id']} | {libro['titulo']} | {libro['autor']} | {libro['anio']} | {estado}\n")
    print("Biblioteca exportada a 'biblioteca.txt'.")

# ── Menú principal ─────────────────────────────

def menu_principal():
    while True:
        print("\n══════════════════════════════")
        print("   SISTEMA DE BIBLIOTECA")
        print("══════════════════════════════")
        print("1. Agregar libro")
        print("2. Mostrar todos los libros")
        print("3. Buscar libro")
        print("4. Prestar libro")
        print("5. Devolver libro")
        print("6. Eliminar libro")
        print("7. Libros por autor")
        print("8. Estadísticas")
        print("9. Exportar a txt")
        print("10. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            agregar_libro()
        elif opcion == "2":
            mostrar_libros()
        elif opcion == "3":
            buscar_libro()
        elif opcion == "4":
            id = int(input("ID del libro a prestar: "))
            prestar_libro(id)
        elif opcion == "5":
            id = int(input("ID del libro a devolver: "))
            devolver_libro(id)
        elif opcion == "6":
            id = int(input("ID del libro a eliminar: "))
            eliminar_libro(id)
        elif opcion == "7":
            libros_por_autor()
        elif opcion == "8":
            estadisticas()
        elif opcion == "9":
            exportar_a_txt()
        elif opcion == "10":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida.")

menu_principal()