from controlador.personaje_ctrl import PersonajeControlador
from vista.personaje_vista import PersonajeVista


class ServicioDummy:
    """Servicio temporal (placeholder)"""
    pass


def main():
    servicio = ServicioDummy()
    vista = PersonajeVista()

    controlador = PersonajeControlador(servicio, vista)
    controlador.ejecutar()


if __name__ == "__main__":
    main()