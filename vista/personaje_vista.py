from modelo.personaje import Personaje


class PersonajeVista:
    """Vista de consola para mostrar información de Personaje."""

    def mostrar_menu_principal(self) -> None:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Crear personaje")
        print("2. Listar personajes")
        print("3. Buscar personaje")
        print("4. Salir")

    def mostrar_personaje(self, personaje: Personaje) -> None:
        print("\n=== PERSONAJE ===")
        print(personaje)

    def mostrar_lista(self, personajes: list) -> None:
        print("\n=== LISTA ===")
        for personaje in personajes:
            print(personaje)

    def pedir_nombre_personaje(self) -> str:
        return input("Ingrese el nombre del personaje: ")

    def mostrar_error(self, mensaje: str) -> None:
        print(f"Error: {mensaje}")