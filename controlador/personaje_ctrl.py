class PersonajeControlador:
    """Controlador que coordina el flujo entre la vista y el servicio."""

    def __init__(self, servicio, vista):
        self.servicio = servicio
        self.vista = vista

        self.opciones = {
            "1": self.crear_personaje,
            "2": self.listar_personajes,
            "3": self.buscar_personaje,
            "4": self.salir
        }

        self.ejecutando = True

    def ejecutar(self):
        while self.ejecutando:
            self.vista.mostrar_menu_principal()
            opcion = input("Seleccione una opción: ")

            comando = self.opciones.get(opcion)
            if comando:
                comando()
            else:
                self.vista.mostrar_error("Opción inválida")

    def crear_personaje(self):
        # TODO: conectar con servicio
        pass

    def listar_personajes(self):
        # TODO: conectar con servicio
        pass

    def buscar_personaje(self):
        # TODO: conectar con servicio
        pass

    def salir(self):
        print("Saliendo...")
        self.ejecutando = False