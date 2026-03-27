from servicio.personaje_servicio import PersonajeServicio
from vista.personaje_vista import PersonajeVista
 
 
class PersonajeControlador:
    """Controlador que coordina el flujo entre la vista y el servicio."""
 
    def __init__(self):
        self.servicio = PersonajeServicio()
        self.vista = PersonajeVista()
 
    def crear(self, nombre: str) -> None:
        # TODO: implementar
        pass
 
    def listar(self) -> None:
        # TODO: implementar
        pass
 
    def buscar(self, id: int) -> None:
        # TODO: implementar
        pass
 