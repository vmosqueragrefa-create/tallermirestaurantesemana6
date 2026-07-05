class Restaurante:
    """
    Clase de servicio que administra los productos.
    """

    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def mostrar_productos(self):
        print("=" * 45)
        print("LISTA DE PRODUCTOS DEL RESTAURANTE")
        print("=" * 45)

        for producto in self.productos:
            print(producto.mostrar_informacion())
            print("-" * 45)
            