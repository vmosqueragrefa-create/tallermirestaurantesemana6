# Restaurante App

Victor Eduardo Mosquera Grefa

---

Este proyecto consiste en un sistema básico para administrar productos de un restaurante utilizando Programación Orientada a Objetos en Python. El sistema permite registrar platillos y bebidas, almacenarlos en una lista y mostrar su información mediante una estructura modular.

---

# Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
│
├── servicios/
│   └── restaurante.py
│
└── main.py
```

---

La clase **Producto** funciona como clase padre.

De ella heredan:

- Platillo
- Bebida

Ambas reutilizan los atributos comunes mediante el uso de `super()`.

---

Se encapsuló el atributo **precio** utilizando:

```python
__precio
```

Su acceso se realiza mediante los métodos:

- obtener_precio()
- cambiar_precio()

Además, el método `cambiar_precio()` valida que el nuevo precio sea mayor que cero.

---

El método:

```python
mostrar_informacion()
```

fue sobrescrito en las clases Platillo y Bebida.

Cuando el programa recorre la lista de productos, Python ejecuta automáticamente la versión correspondiente al tipo del objeto.

---

## Mi reflexión

La Programación Orientada a Objetos permite desarrollar aplicaciones más organizadas, reutilizables y fáciles de mantener. La aplicación de herencia evita repetir código, la encapsulación protege la información importante y el polimorfismo hace posible utilizar un mismo método con comportamientos diferentes según el tipo de objeto. Estas características mejoran la calidad del software y facilitan futuras ampliaciones del sistema.