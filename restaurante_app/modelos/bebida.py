from modelos.producto import Producto


class Bebida(Producto):
    """
    Clase hija que representa una bebida.
    """

    def __init__(self, nombre, precio, disponible, volumen):
        super().__init__(nombre, precio, disponible)
        self.volumen = volumen

    # Polimorfismo
    def mostrar_informacion(self):
        informacion = super().mostrar_informacion()

        return (
            f"{informacion}\n"
            f"Volumen: {self.volumen} ml"
        )
    