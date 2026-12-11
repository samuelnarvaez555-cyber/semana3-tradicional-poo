from mascota import Mascota


def main():
    """Crea al menos dos objetos de Mascota y ejecuta sus métodos."""
    mascota1 = Mascota("Toby", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    print("--- Mascota 1 ---")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("\n--- Mascota 2 ---")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()