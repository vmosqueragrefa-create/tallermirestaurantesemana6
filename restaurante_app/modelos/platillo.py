from modelos.producto import Producto


class Platillo(Producto):
    """
    Clase hija que representa un platillo.
    """

    def __init__(self, nombre, precio, disponible, tipo_platillo):
        super().__init__(nombre, precio, disponible)
        self.tipo_platillo = tipo_platillo

    # Polimorfismo
    def mostrar_informacion(self):
        informacion = super().mostrar_informacion()

        return (
            f"{informacion}\n"
            f"Tipo de platillo: {self.tipo_platillo}"
        )
    