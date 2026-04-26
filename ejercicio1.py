# -------- CLASE LIBRO --------
class Libro:
    def __init__(self, nombre, autor, anio):
        self.nombre = nombre
        self.autor = autor
        self.anio = anio

    def mostrar(self):
        print(f"Libro: {self.nombre} | Autor: {self.autor} | Año: {self.anio}")


# -------- CLASE BIBLIOTECA --------
class Biblioteca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_libro(self, nombre_libro):
        encontrado = False
        for libro in self.libros:
            if libro.nombre.lower() == nombre_libro.lower():
                libro.mostrar()
                encontrado = True
        if not encontrado:
            print("Libro no encontrado")

    def mostrar(self):
        print(f"\nBiblioteca: {self.nombre}")
        for libro in self.libros:
            libro.mostrar()

    def cantidad_libros(self):
        return len(self.libros)


# -------- MAIN --------
def main():
    b1 = Biblioteca("Central")
    b2 = Biblioteca("Zona Sur")

    b1.agregar_libro(Libro("Java", "Autor1", 2020))
    b1.agregar_libro(Libro("Python", "Autor2", 2021))

    b2.agregar_libro(Libro("C++", "Autor3", 2019))
    b2.agregar_libro(Libro("Java", "Autor4", 2022))

    # Buscar libro
    b1.buscar_libro("Java")

    # Mostrar biblioteca con más libros
    if b1.cantidad_libros() > b2.cantidad_libros():
        b1.mostrar()
    elif b2.cantidad_libros() > b1.cantidad_libros():
        b2.mostrar()
    else:
        b1.mostrar()
        b2.mostrar()


if __name__ == "__main__":
    main()