from decimal import Decimal, InvalidOperation
from database.catalogo import obtener_producto_por_id

DESIMALES = 2


def _a_decimal(precio):
    """Devuelve el precio como Decimal; None si no es un número finito válido."""
    if isinstance(precio, bool):
        return None
    try:
        valor = Decimal(str(precio))
    except (InvalidOperation, TypeError, ValueError):
        return None
    if not valor.is_finite() or valor < 0:
        return None
    return valor


class Carrito:
    def __init__(self):
        # {id_producto: cantidad}
        self._items = {}

    def agregar(self, producto_id, cantidad=1):
        if isinstance(producto_id, bool) or not isinstance(producto_id, int):
            return False
        producto = obtener_producto_por_id(producto_id)
        if producto is None:
            return False

        precio = _a_decimal(producto.get("precio"))
        if precio is None:
            return False

        if isinstance(cantidad, bool) or not isinstance(cantidad, int) or cantidad < 1:
            return False

        self._items[producto_id] = self._items.get(producto_id, 0) + cantidad
        return True

    def incrementar(self, producto_id):
        if isinstance(producto_id, bool) or not isinstance(producto_id, int):
            return False
        return self._cambiar(producto_id, 1)

    def decrementar(self, producto_id):
        if isinstance(producto_id, bool) or not isinstance(producto_id, int):
            return False
        return self._cambiar(producto_id, -1)

    def _cambiar(self, producto_id, cambio):
        if isinstance(producto_id, bool) or not isinstance(producto_id, int):
            return False
        if producto_id not in self._items:
            return False
        nueva_cantidad = self._items[producto_id] + cambio
        if nueva_cantidad < 1:
            return False
        self._items[producto_id] = nueva_cantidad
        return True

    def eliminar(self, producto_id):
        if isinstance(producto_id, bool) or not isinstance(producto_id, int):
            return False
        if producto_id in self._items:
            del self._items[producto_id]
            return True
        return False

    def obtener(self, producto_id):
        return self._items.get(producto_id)

    def get_items(self):
        """Devuelve una lista de líneas: nombre, imagen, precio, cantidad y subtotal."""
        lineas = []
        total = Decimal("0")
        for producto_id, cantidad in self._items.items():
            producto = obtener_producto_por_id(producto_id)
            if producto is None:
                continue
            precio = _a_decimal(producto.get("precio"))
            if precio is None:
                continue
            subtotal = precio * cantidad
            total += subtotal
            lineas.append(
                {
                    "id": producto_id,
                    "nombre": producto["nombre"],
                    "imagen": producto.get("imagen"),
                    "precio": precio,
                    "cantidad": cantidad,
                    "subtotal": subtotal,
                }
            )
        return lineas, total.quantize(Decimal("0.01"))

    @property
    def contador(self):
        return sum(self._items.values())

    def esta_vacio(self):
        return self.contador == 0