from database.catalogo import CATALOGO_PRODUCTOS


def obtener_productos_por_categoria(categoria):
    """Devuelve los productos de la categoría seleccionada."""
    return [producto for producto in CATALOGO_PRODUCTOS if producto["categoria"] == categoria]
