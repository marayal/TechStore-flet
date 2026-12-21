import unicodedata
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from database.catalogo import CATALOGO_PRODUCTOS, obtener_producto_por_id as buscar_producto


def es_oferta(producto):
    """Un descuento válido mayor que cero convierte el producto en oferta."""
    descuento = producto.get("descuento")
    if isinstance(descuento, bool):
        return False
    try:
        valor = Decimal(str(descuento))
    except (InvalidOperation, TypeError, ValueError):
        return False
    return valor.is_finite() and 0 < valor <= 100


def calcular_precio_oferta(precio_anterior, descuento):
    """Calcula el precio final con dos decimales."""
    precio = Decimal(str(precio_anterior))
    porcentaje = Decimal(str(descuento))
    return (precio * (1 - porcentaje / 100)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def preparar_producto(producto):
    if producto is None:
        return None
    resultado = producto.copy()
    if resultado.get("precio") is None and es_oferta(resultado):
        resultado["precio"] = calcular_precio_oferta(resultado["precio_anterior"], resultado["descuento"])
    return resultado


def obtener_catalogo_productos():
    return [preparar_producto(producto) for producto in CATALOGO_PRODUCTOS]


def obtener_producto_por_id(producto_id):
    return preparar_producto(buscar_producto(producto_id))


def obtener_productos_por_categoria(categoria):
    return [producto for producto in obtener_catalogo_productos() if producto["categoria"] == categoria or categoria in producto.get("categorias_adicionales", [])]


def obtener_productos_en_oferta():
    return [producto for producto in obtener_catalogo_productos() if es_oferta(producto)]


def obtener_marcas():
    """Devuelve las marcas del catálogo sin duplicados."""
    return sorted({producto["marca"] for producto in obtener_catalogo_productos() if producto.get("marca")})


def obtener_productos_por_marca(marca):
    return [producto for producto in obtener_catalogo_productos() if producto.get("marca") == marca]


def obtener_productos_agrupados_por_marca():
    """Agrupa las tarjetas por marca y ordena los nombres de cada grupo."""
    grupos = {}
    for producto in obtener_catalogo_productos():
        marca = producto.get("marca") or "Sin marca"
        grupos.setdefault(marca, []).append(producto)

    return {
        marca: sorted(grupos[marca], key=lambda producto: producto["nombre"].casefold())
        for marca in sorted(grupos, key=str.casefold)
    }


def normalizar_busqueda(texto):
    """Permite buscar sin distinguir mayusculas ni tildes."""
    texto = unicodedata.normalize("NFKD", texto.casefold())
    return "".join(c for c in texto if not unicodedata.combining(c))


def buscar_productos(consulta):
    palabras = normalizar_busqueda(consulta).split()
    if not palabras:
        return []
    resultados = []
    for producto in obtener_catalogo_productos():
        campos = [producto.get("nombre", ""), producto.get("marca", ""),
                  producto.get("categoria", ""), *producto.get("categorias_adicionales", [])]
        texto = normalizar_busqueda(" ".join(campos))
        if all(palabra in texto for palabra in palabras):
            resultados.append(producto)
    return resultados
