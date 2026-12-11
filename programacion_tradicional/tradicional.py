def registrar_mascota():
    """Solicita los datos básicos de una mascota por teclado."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()
    edad = input("Ingrese la edad de la mascota: ").strip()
    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra la información registrada de forma organizada."""
    print("\n--- Registro de Mascota (Programación Tradicional) ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad}")


def main():
    """Función principal que coordina el programa."""
    nombre, especie, edad = registrar_mascota()
    mostrar_mascota(nombre, especie, edad)


if __name__ == "__main__":
    main()