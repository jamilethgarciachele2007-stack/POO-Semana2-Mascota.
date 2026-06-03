# =====================================================================
# Asignatura: Programación Orientada a Objetos - Semana 2
# Propósito: Representación de un objeto del mundo real mediante POO
# =====================================================================

# 1. DEFINICIÓN DE LA CLASE
class Mascota:
    """
    Clase que representa a mascota del mundo real.
    """
    # El constructor inicializa los 3 atributos requeridos
    def __init__(self, nombre: str, especie: str, edad: int):
        self.nombre = nombre        # Atributo 1: Nombre de la mascota
        self.especie = especie      # Atributo 2: Tipo de animal (Perro, Gato, etc.)
        self.edad = edad            # Atributo 3: Edad en años

    # MÉTODO 1: Realizar una acción (hacer un sonido)
    def hacer_sonido(self, sonido: str):
        print(f"¡{self.nombre} ({self.especie}) dice: {sonido}!")

    # MÉTODO 2: Modificar un atributo (cumplir años)
    def cumplir_anos(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños {self.nombre}! Ahora tienes {self.edad} años.")


# =====================================================================
# CREACIÓN Y USO DE OBJETOS (Instanciación)
# =====================================================================
if __name__ == "__main__":
    print("--- Demostración de Programación Orientada a Objetos --- \n")

    # Creación del Objeto 1
    mascota1 = Mascota("Max", "Perro", 3)
    
    # Creación del Objeto 2
    mascota2 = Mascota("Luna", "Gato", 2)

    # Evidencia de uso del Objeto 1
    print(f"Mascota 1 -> Nombre: {mascota1.nombre}, Especie: {mascota1.especie}, Edad: {mascota1.edad}")
    mascota1.hacer_sonido("¡Guau, guau!")
    mascota1.cumplir_anos()
    
    print("-" * 60)

    # Evidencia de uso del Objeto 2
    print(f"Mascota 2 -> Nombre: {mascota2.nombre}, Especie: {mascota2.especie}, Edad: {mascota2.edad}")
    mascota2.hacer_sonido("¡Miau!")
