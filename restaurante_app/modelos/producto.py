class Producto:
    """
    Clase padre que representa un producto general del restaurante.
    """

    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        self.__precio = precio      # Encapsulación
        self.disponible = disponible

    # Método getter
    def obtener_precio(self):
        return self.__precio

    # Método setter con validación
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Error: El precio debe ser mayor que cero.")

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"

        return (
            f"Producto: {self.nombre}\n"
            f"Precio: ${self.__precio:.2f}\n"
            f"Estado: {estado}"
        )
    