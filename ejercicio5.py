# -------- CLASE BASE --------
class Animal:
    def __init__(self, nombre, edad, dueno):
        self.nombre = nombre
        self.edad = edad
        self.dueno = dueno


# -------- PERRO --------
class Perro(Animal):
    def __init__(self, nombre, edad, dueno, requiere_bozo, ladra_fuerte):
        super().__init__(nombre, edad, dueno)
        self.requiere_bozo = requiere_bozo
        self.ladra_fuerte = ladra_fuerte

    def mostrar(self):
        print(f"Perro: {self.nombre} | Edad: {self.edad} | Dueño: {self.dueno}")


# -------- GATO --------
class Gato(Animal):
    def __init__(self, nombre, edad, dueno, caza_ratones, toma_leche):
        super().__init__(nombre, edad, dueno)
        self.caza_ratones = caza_ratones
        self.toma_leche = toma_leche

    def mostrar(self):
        print(f"Gato: {self.nombre} | Edad: {self.edad} | Dueño: {self.dueno}")


# -------- CENTRO VETERINARIO --------
class CentroVeterinario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.perros = []
        self.gatos = []

    def agregar_perro(self, perro):
        self.perros.append(perro)

    def agregar_gato(self, gato):
        self.gatos.append(gato)

    # Ordenar perros por edad
    def ordenar_perros(self):
        self.perros.sort(key=lambda p: p.edad)

    # Ordenar gatos (los que toman leche primero)
    def ordenar_gatos(self):
        self.gatos.sort(key=lambda g: (not g.toma_leche, g.edad, g.nombre))

    # Verificar dueño
    def verificar_dueno(self, dueno):
        contador = 0
        for p in self.perros:
            if p.dueno.lower() == dueno.lower():
                contador += 1
        for g in self.gatos:
            if g.dueno.lower() == dueno.lower():
                contador += 1

        print(f"El dueño {dueno} tiene {contador} animales")

    def mostrar(self):
        print(f"\nCentro Veterinario: {self.nombre}")
        print("Perros:")
        for p in self.perros:
            p.mostrar()
        print("Gatos:")
        for g in self.gatos:
            g.mostrar()


# -------- MAIN --------
def main():
    cv = CentroVeterinario("Vet 1")

    cv.agregar_perro(Perro("Firulais", 5, "Juan", True, True))
    cv.agregar_perro(Perro("Max", 3, "Juan", False, True))

    cv.agregar_gato(Gato("Michi", 2, "Ana", True, True))
    cv.agregar_gato(Gato("Pelusa", 4, "Ana", False, False))

    cv.ordenar_perros()
    cv.ordenar_gatos()

    cv.mostrar()

    cv.verificar_dueno("Juan")


if __name__ == "__main__":
    main()