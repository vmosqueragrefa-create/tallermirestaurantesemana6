from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():

    restaurante = Restaurante()

    
    platillo1 = Platillo(
        "Arroz con Pollo",
        6.50,
        True,
        "Plato fuerte"
    )

    platillo2 = Platillo(
        "Ensalada César",
        5.75,
        True,
        "Entrada"
    )

    
    bebida1 = Bebida(
        "Jugo de Naranja",
        2.50,
        True,
        500
    )

    bebida2 = Bebida(
        "Limonada",
        2.00,
        False,
        400
    )

    
    bebida1.cambiar_precio(3.00)

   
    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)

    
    restaurante.mostrar_productos()


if __name__ == "__main__":
    main()
    