class Personaje:
    """Modelo que representa a un personaje del RPG."""
 
    def __init__(self, id: int, nombre: str, nivel: int, puntos_salud: int):
        self.id = id
        self.nombre = nombre
        self.nivel = nivel
        self.puntos_salud = puntos_salud
 
    def __str__(self) -> str:
        return (
            f"Personaje(id={self.id}, nombre='{self.nombre}', "
            f"nivel={self.nivel}, puntos_salud={self.puntos_salud})"
        )
 