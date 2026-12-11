class Mascota:
    """Representa una mascota con su nombre, especie, edad y comportamientos."""

    def __init__(self, nombre, especie, edad):
    
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra en pantalla la información básica de la mascota."""
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad}")

    def hacer_sonido(self):
        """Emite un sonido característico según la especie de la mascota."""
        especie_min = self.especie.lower()
        if "perro" in especie_min:
            sonido = "¡Guau, guau!"
        elif "gato" in especie_min:
            sonido = "¡Miau!"
        elif "ave" in especie_min or "pájaro" in especie_min or "pajaro" in especie_min:
            sonido = "¡Pío, pío!"
        else:
            sonido = "¡Sonido de mascota!"
        print(f"{self.nombre} ({self.especie}) hace: {sonido}")