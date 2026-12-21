import flet as ft
from database.catalogo import CATEGORIAS_PRODUCTO
from backend.catalogo import (
    es_oferta,
    obtener_catalogo_productos,
    buscar_productos,
    obtener_marcas,
    obtener_productos_agrupados_por_marca,
    obtener_productos_por_marca,
    obtener_productos_en_oferta,
    obtener_productos_por_categoria,
)
from backend.carrito import Carrito
from frontend.temas import MODOS_TEMA, aplicar_tema
from frontend.sesion import crear_panel_login
from frontend.sesion import crear_panel_login
# ============ Constantes de diseño ============
# Colores (ajustables para personalizar la tienda)
FONDO_GENERAL = ft.Colors.SURFACE
SUPERFICIE = ft.Colors.SURFACE_CONTAINER_LOW
SUPERFICIE_TARJETA = ft.Colors.SURFACE_CONTAINER_HIGH
TEXTO_PRINCIPAL = ft.Colors.ON_SURFACE
TEXTO_SECUNDARIO = ft.Colors.ON_SURFACE_VARIANT
ACENTO_VIOLETA = ft.Colors.PRIMARY
ACENTO_BRILLANTE = ft.Colors.SECONDARY
BORDE_TENU = ft.Colors.OUTLINE_VARIANT

# Espaciado y tamaños (ajustables para personalizar la disposici\u00f3n)
MARGEN_LATERAL = 18
ESPACIADO_SECCION = 24
RADIO_ESQUINA = 12
ALTO_BANNER = 260
ANCHO_TARJETA_PRODUCTO = 210
ALTO_TARJETA_PRODUCTO = 360
ALTO_IMAGEN_PRODUCTO = 140
ALTO_NOMBRE_PRODUCTO = 40
ALTO_DESCRIPCION_PRODUCTO = 34
ALTO_PRECIO_PRODUCTO = 24
ANCHO_PANEL_CARRITO = 440
ESPACIADO_CUADRICULA = 16

# Claves y textos de la secci\u00f3n "Todos los productos" (ajustables)
CLAVE_SECCION_TODOS = "todos_los_productos"
TITULO_TODOS_LOS_PRODUCTOS = "Todos los productos"
MENSAJE_CATALOGO_VACIO = "No hay productos disponibles por el momento."


# ============ Helpers de componentes ============

def _boton_relleno(texto, icono=None, color_fondo=ACENTO_VIOLETA, ancho=None, al_click=None):
    return ft.FilledButton(
        texto,
        icon=icono,
        style=ft.ButtonStyle(bgcolor=color_fondo),
        width=ancho,
        on_click=al_click,
    )


def _boton_borde(texto, icono=None, ancho=None):
    return ft.OutlinedButton(
        texto,
        icon=icono,
        style=ft.ButtonStyle(side=ft.Border.all(1, BORDE_TENU)),
        width=ancho,
    )


def _contenedor(contenido, padding=16, ancho=None, alto=None):
    return ft.Container(
        content=contenido,
        bgcolor=SUPERFICIE_TARJETA,
        border_radius=RADIO_ESQUINA,
        padding=padding,
        width=ancho,
        height=alto,
    )


def _bloque_imagen_simulada(ancho=60, alto=60, color=SUPERFICIE):
    return ft.Container(
        width=ancho,
        height=alto,
        bgcolor=color,
        border_radius=8,
        border=ft.Border.all(1, BORDE_TENU),
        alignment=ft.Alignment.CENTER,
    )


# Datos de contacto de Tech Store
# Completa las URL con los perfiles oficiales de la empresa.
REDES_SOCIALES = {
    "Facebook": "https://www.facebook.com/techstore",
    "Instagram": "https://www.instagram.com/techstore/",
    "TikTok": "https://www.tiktok.com/@techstore",
}

# ============ Secciones de la interfaz ============

def _encabezado(contador_carrito, al_abrir_carrito, al_inicio, al_todos, al_categoria, al_ofertas, al_gaming, al_marca, al_todas_marcas, al_ayuda, al_mi_cuenta, al_buscar, navegacion, selector_tema):
    # --- Fila 1: logotipo, categor\u00edas, buscador, accesos ---
    logo = ft.Row(
        controls=[
            ft.Container(
                content=ft.Text("T", size=32, weight=ft.FontWeight.BOLD, color=ACENTO_VIOLETA),
                bgcolor=SUPERFICIE_TARJETA,
                border_radius=8,
                padding=8,
            ),
            ft.Text(
                spans=[
                    ft.TextSpan("Tech ", style=ft.TextStyle(color=TEXTO_PRINCIPAL)),
                    ft.TextSpan("Store", style=ft.TextStyle(color=ACENTO_VIOLETA)),
                ],
                size=22,
                weight=ft.FontWeight.BOLD,
                font_family="Roboto",
            ),
        ],
        spacing=8,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    async def ejecutar_busqueda(e=None):
        await al_buscar(campo_busqueda.value or "")

    campo_busqueda = ft.TextField(
        on_submit=ejecutar_busqueda,
        hint_text="Buscar productos, marcas o categor\u00edas...",
        hint_style=ft.TextStyle(color=TEXTO_SECUNDARIO),
        border=ft.Border.all(1, BORDE_TENU),
        border_radius=8,
        filled=True,
        bgcolor=SUPERFICIE_TARJETA,
        width=420,
        content_padding=ft.Padding.symmetric(horizontal=16, vertical=14),
    )
    btn_buscar = ft.FilledButton(
        "",
        icon=ft.Icons.SEARCH,
        on_click=ejecutar_busqueda,
        style=ft.ButtonStyle(bgcolor=ACENTO_VIOLETA),
        width=44,
    )

    fila_busqueda = ft.Row(
        controls=[campo_busqueda, btn_buscar],
        spacing=8,
        alignment=ft.MainAxisAlignment.CENTER,
    )

    def _acceso(icono, texto, contador=False, al_click=None):
        controles = [
            ft.Icon(icono, size=18, color=TEXTO_PRINCIPAL),
            ft.Text(texto, size=13, color=TEXTO_PRINCIPAL),
        ]
        if contador:
            controles.append(
                ft.Container(
                    content=contador_carrito,
                    bgcolor=ACENTO_VIOLETA,
                    border_radius=10,
                    padding=ft.Padding.symmetric(horizontal=6, vertical=2),
                )
            )
        return ft.Container(
            content=ft.Row(
                controls=controles,
                spacing=6,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor=SUPERFICIE_TARJETA,
            border_radius=20,
            padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            on_click=al_click,
        )

    fila_derecha = ft.Row(
        controls=[
            selector_tema,
            _acceso(ft.Icons.PERSON, "Mi cuenta", al_click=al_mi_cuenta),
            _acceso(ft.Icons.FAVORITE_BORDER, "Favoritos"),
            _acceso(ft.Icons.SHOPPING_CART, "Carrito", contador=True, al_click=al_abrir_carrito),
        ],
        spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    fila1 = ft.Row(
        controls=[logo, fila_busqueda, fila_derecha],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    def etiqueta_nav(texto, seleccionado=False):
        etiqueta = ft.Text(
            texto, size=14,
            weight=ft.FontWeight.BOLD if seleccionado else ft.FontWeight.NORMAL,
            color=ACENTO_VIOLETA if seleccionado else TEXTO_SECUNDARIO,
        )
        navegacion[texto] = etiqueta
        return etiqueta

    def item_nav(texto, al_click=None, insignia=False):
        controles = [etiqueta_nav(texto, seleccionado=texto == "Inicio")]
        if insignia:
            controles.append(ft.Text("·", size=10, color=ACENTO_VIOLETA))
        return ft.Container(
            content=ft.Row(controls=controles, spacing=4, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            padding=ft.Padding.symmetric(horizontal=16, vertical=8),
            on_click=al_click,
        )

    def crear_seleccion(categoria):
        async def seleccionar(e):
            await al_categoria(categoria)
        return seleccionar

    menu_productos = ft.PopupMenuButton(
        content=ft.Row(
            controls=[etiqueta_nav("Productos"), ft.Icon(ft.Icons.ARROW_DROP_DOWN, size=18, color=TEXTO_SECUNDARIO)],
            spacing=2, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        items=[
            ft.PopupMenuItem(content=ft.Text("Todos los productos"), on_click=al_todos),
            *[ft.PopupMenuItem(content=ft.Text(categoria), on_click=crear_seleccion(categoria))
              for categoria in CATEGORIAS_PRODUCTO],
        ],
        tooltip="Seleccionar categoría",
    )
    def crear_seleccion_marca(marca):
        async def seleccionar(e):
            await al_marca(marca)
        return seleccionar

    menu_marcas = ft.PopupMenuButton(
        content=ft.Row(
            controls=[etiqueta_nav("Marcas"), ft.Icon(ft.Icons.ARROW_DROP_DOWN, size=18, color=TEXTO_SECUNDARIO)],
            spacing=2, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        items=[ft.PopupMenuItem(content=ft.Text("Mostrar todas las marcas"), on_click=al_todas_marcas),
               *[ft.PopupMenuItem(content=ft.Text(marca), on_click=crear_seleccion_marca(marca))
                 for marca in obtener_marcas()]],
        tooltip="Seleccionar marca",
    )
    fila2 = ft.Row(
        controls=[
            item_nav("Inicio", al_click=al_inicio),
            ft.Container(content=menu_productos, padding=ft.Padding.symmetric(horizontal=16, vertical=8)),
            item_nav("Ofertas", al_click=al_ofertas, insignia=True),
            item_nav("Gaming", al_click=al_gaming),
            ft.Container(content=menu_marcas, padding=ft.Padding.symmetric(horizontal=16, vertical=8)),
            item_nav("Ayuda", al_click=al_ayuda),
        ],
        spacing=0,
    )

    return ft.Container(
        content=ft.Column(controls=[fila1, fila2], spacing=16),
        padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL, vertical=16),
        bgcolor=FONDO_GENERAL,
    )


def _banner_principal(al_ver_todos, al_ofertas):
    # Texto izquierda
    texto_titulo = ft.Text(
        spans=[
            ft.TextSpan("Tecnolog\u00eda ", ft.TextStyle(size=34, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL)),
            ft.TextSpan("que destaca", ft.TextStyle(size=34, weight=ft.FontWeight.BOLD, color=ACENTO_VIOLETA)),
        ],
    )
    texto_subtitulo = ft.Text(
        "Laptops, PCs, componentes, monitores y accesorios con el rendimiento, dise\u00f1o y calidad que necesitas.",
        size=16,
        color=TEXTO_SECUNDARIO,
    )

    btn_ver_productos = _boton_relleno("Ver productos", icono=ft.Icons.SHOPPING_CART, color_fondo=ACENTO_BRILLANTE, ancho=160)
    btn_ofertas = _boton_borde("Descubrir ofertas", icono=ft.Icons.LOCAL_OFFER, ancho=180)
    btn_ver_productos.on_click = al_ver_todos
    btn_ofertas.on_click = al_ofertas

    columna_izq = ft.Column(
        controls=[
            texto_titulo,
            ft.Container(height=12),
            texto_subtitulo,
            ft.Container(height=20),
            ft.Row(controls=[btn_ver_productos, ft.Container(width=12), btn_ofertas], spacing=0),
        ],
        spacing=0,
        expand=True,
    )

    # Bloques visuales simulando productos (derecha)
    def _bloque_producto(icono_nombre, etiqueta):
        return ft.Container(
            content=ft.Column(
                controls=[
                    _bloque_imagen_simulada(ancho=56, alto=56),
                    ft.Container(height=8),
                    ft.Icon(icono_nombre, size=20, color=ACENTO_VIOLETA),
                    ft.Container(height=6),
                    ft.Text(etiqueta, size=11, color=TEXTO_SECUNDARIO, text_align=ft.TextAlign.CENTER),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0,
            ),
            width=90,
        )

    composicion = ft.Row(
        controls=[
            _bloque_producto(ft.Icons.LAPTOP, "Laptop"),
            _bloque_producto(ft.Icons.DESKTOP_WINDOWS, "PC gamer"),
            _bloque_producto(ft.Icons.MONITOR, "Monitor"),
            _bloque_producto(ft.Icons.HEADPHONES, "Aud\u00edfonos"),
            _bloque_producto(ft.Icons.KEYBOARD, "Teclado"),
            _bloque_producto(ft.Icons.MOUSE, "Rat\u00f3n"),
            _bloque_producto(ft.Icons.PHONE, "Tel\u00e9fono"),
        ],
        spacing=10,
        alignment=ft.MainAxisAlignment.CENTER,
        vertical_alignment=ft.CrossAxisAlignment.END,
    )

    columna_der = ft.Container(
        content=composicion,
        alignment=ft.Alignment.CENTER,
        expand=True,
    )

    indicadores = ft.Row(
        controls=[
            ft.Container(width=8, height=8, bgcolor=ACENTO_VIOLETA, border_radius=4),
            ft.Container(width=8, height=8, bgcolor=BORDE_TENU, border_radius=4),
            ft.Container(width=8, height=8, bgcolor=BORDE_TENU, border_radius=4),
        ],
        spacing=6,
        alignment=ft.MainAxisAlignment.CENTER,
    )

    fila_contenido = ft.Row(
        controls=[columna_izq, ft.Container(width=30), columna_der],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Container(content=fila_contenido, padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL, vertical=20)),
                ft.Container(content=indicadores, alignment=ft.Alignment.CENTER, padding=ft.Padding.symmetric(vertical=12)),
            ],
            spacing=0,
        ),
        bgcolor=SUPERFICIE,
        border_radius=RADIO_ESQUINA,
        padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL, vertical=24),
    )


def _fila_categorias(al_categoria):
    categorias = [
        ("Laptops", ft.Icons.LAPTOP),
        ("PCs", ft.Icons.DESKTOP_WINDOWS),
        ("Componentes", ft.Icons.MEMORY),
        ("Monitores", ft.Icons.MONITOR),
        ("Audio", ft.Icons.HEADPHONES),
        ("Gaming", ft.Icons.GAMEPAD),
    ]

    tarjetas = []
    for nombre, icono_nombre in categorias:
        tarjeta = ft.Container(
            content=ft.Column(
                controls=[
                    _bloque_imagen_simulada(ancho=52, alto=52),
                    ft.Container(height=10),
                    ft.Icon(icono_nombre, size=22, color=ACENTO_VIOLETA),
                    ft.Container(height=8),
                    ft.Text(nombre, size=14, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL, text_align=ft.TextAlign.CENTER),
                    ft.Container(height=6),
                    ft.Text("Ver productos \u203a", size=12, color=ACENTO_VIOLETA),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0,
            ),
            bgcolor=SUPERFICIE_TARJETA,
            border_radius=RADIO_ESQUINA,
            padding=16,
            width=150,
            on_click=lambda e, categoria=nombre: al_categoria(categoria),
        )
        tarjetas.append(tarjeta)

    return ft.Container(
        content=ft.Row(controls=tarjetas, wrap=True, spacing=12, run_spacing=12),
        padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL),
    )


def _tarjeta_producto(producto, al_agregar):
    # Datos obtenidos desde el catalogo temporal (frontend/catalogo.py)
    nombre = producto["nombre"]
    especificaciones = producto["descripcion"]
    precio = producto["precio"]
    precio_anterior = producto["precio_anterior"]
    etiqueta = (f"−{producto['descuento']:g}%" if es_oferta(producto) else producto["etiqueta"])
    imagen = producto["imagen"]    # Esquina superior derecha: coraz\u00f3n decorativo
    corazon = ft.Container(
        content=ft.Icon(ft.Icons.FAVORITE_BORDER, size=16, color=TEXTO_SECUNDARIO),
        bgcolor=SUPERFICIE,
        border_radius=20,
        padding=6,
        right=12,
        top=12,
    )

    # Etiqueta (Más vendido / Oferta)
    badge = None
    if etiqueta:
        badge = ft.Container(
            content=ft.Text(etiqueta, size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.ON_PRIMARY),
            bgcolor=ACENTO_VIOLETA,
            border_radius=4,
            padding=ft.Padding.symmetric(horizontal=6, vertical=2),
            left=12,
            top=12,
        )

    imagen_control = ft.Image(
        src=imagen,
        width=ANCHO_TARJETA_PRODUCTO - 48,
        height=ALTO_IMAGEN_PRODUCTO - 16,
        fit=ft.BoxFit.CONTAIN,
        error_content=ft.Icon(ft.Icons.IMAGE, size=40, color=TEXTO_SECUNDARIO),
    )

    imagen_con_badges = ft.Stack(
        width=ANCHO_TARJETA_PRODUCTO - 32,
        height=ALTO_IMAGEN_PRODUCTO,
        controls=[
            ft.Container(
                content=imagen_control,
                width=ANCHO_TARJETA_PRODUCTO - 32,
                height=ALTO_IMAGEN_PRODUCTO,
                alignment=ft.Alignment.CENTER,
                bgcolor=SUPERFICIE,
                border_radius=8,
            ),
            corazon,
        ] + ([badge] if badge else []),
    )

    precio_texto = ft.Text(f"${precio:,.2f}", size=16, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL)
    if precio_anterior:
        precio_fila = ft.Row(
            controls=[
                precio_texto,
                ft.Container(width=6),
                ft.Text(f"${precio_anterior:,.2f}", size=12, color=TEXTO_SECUNDARIO,
                        style=ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH, decoration_color="#FF0000")),
            ],
            spacing=0,
        )
    else:
        precio_fila = precio_texto

    btn_agregar = _boton_relleno(
        "Agregar al carrito",
        icono=ft.Icons.SHOPPING_CART,
        ancho=ANCHO_TARJETA_PRODUCTO - 32,
        al_click=lambda e: al_agregar(producto["id"], e.control),
    )

    contenido = ft.Column(
        controls=[
            ft.Container(
                content=imagen_con_badges,
                alignment=ft.Alignment.CENTER,
            ),
            ft.Container(height=12),
            ft.Container(
                height=ALTO_NOMBRE_PRODUCTO,
                alignment=ft.Alignment.TOP_LEFT,
                content=ft.Text(nombre, size=14, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL,
                                max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
            ),
            ft.Container(height=6),
            ft.Container(
                height=ALTO_DESCRIPCION_PRODUCTO,
                alignment=ft.Alignment.TOP_LEFT,
                content=ft.Text(especificaciones, size=12, color=TEXTO_SECUNDARIO,
                                max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
            ),
            ft.Container(height=10),
            ft.Container(height=ALTO_PRECIO_PRODUCTO, alignment=ft.Alignment.CENTER_LEFT, content=precio_fila),
            ft.Container(expand=True),
            btn_agregar,
        ],
        spacing=0,
    )

    return ft.Container(
        content=contenido,
        bgcolor=SUPERFICIE_TARJETA,
        border_radius=RADIO_ESQUINA,
        padding=16,
        width=ANCHO_TARJETA_PRODUCTO,
        height=ALTO_TARJETA_PRODUCTO,
    )


def _productos_destacados(al_agregar, al_ver_todos=None):
    productos = [p for p in obtener_catalogo_productos() if p["destacado"]]
    tarjetas = [_tarjeta_producto(p, al_agregar) for p in productos]

    texto_ver_todos = ft.Text(
        "Ver todos los productos \u203a",
        size=14,
        color=ACENTO_VIOLETA,
        weight=ft.FontWeight.BOLD,
    )
    enlace_ver_todos = (
        ft.GestureDetector(
            content=texto_ver_todos,
            on_tap=al_ver_todos,
            mouse_cursor=ft.MouseCursor.CLICK,
        )
        if al_ver_todos
        else texto_ver_todos
    )

    encabezado_seccion = ft.Row(
        controls=[
            ft.Text("Productos destacados", size=20, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL),
            ft.Container(expand=True),
            enlace_ver_todos,
        ],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    return ft.Container(
        content=ft.Column(
            controls=[
                encabezado_seccion,
                ft.Container(height=16),
                ft.Row(controls=tarjetas, wrap=True, spacing=ESPACIADO_CUADRICULA, run_spacing=ESPACIADO_CUADRICULA),
            ],
            spacing=0,
        ),
        padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL),
    )


def _todos_los_productos(al_agregar):
    # Reutiliza el cat\u00e1logo temporal y la misma tarjeta de producto
    productos = obtener_catalogo_productos()
    if productos:
        cuadricula = ft.Row(
            controls=[_tarjeta_producto(p, al_agregar) for p in productos],
            wrap=True,
            spacing=ESPACIADO_CUADRICULA,
            run_spacing=ESPACIADO_CUADRICULA,
        )
    else:
        cuadricula = ft.Container(
            content=ft.Text(MENSAJE_CATALOGO_VACIO, size=14, color=TEXTO_SECUNDARIO),
            padding=ft.Padding.symmetric(vertical=24),
        )

    return ft.Container(
        key=ft.ScrollKey(CLAVE_SECCION_TODOS),
        content=ft.Column(
            controls=[
                ft.Text(TITULO_TODOS_LOS_PRODUCTOS, size=20, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL),
                ft.Container(height=16),
                cuadricula,
            ],
            spacing=0,
        ),
        padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL),
    )


def _banner_ofertas(al_ofertas):
    texto_titulo = ft.Text(
        spans=[
            ft.TextSpan("Ofertas especiales ", ft.TextStyle(size=24, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL)),
            ft.TextSpan("de la semana", ft.TextStyle(size=24, weight=ft.FontWeight.BOLD, color=ACENTO_VIOLETA)),
        ],
    )
    texto_subtitulo = ft.Text("Descuentos en laptops, componentes, perifericos y m\u00e1s.", size=14, color=TEXTO_SECUNDARIO)
    btn_ver_ofertas = _boton_borde("Ver ofertas \u203a", icono=ft.Icons.STORE, ancho=140)
    btn_ver_ofertas.on_click = al_ofertas

    motivo = ft.Row(
        controls=[
            _bloque_imagen_simulada(ancho=40, alto=40, color=SUPERFICIE),
            _bloque_imagen_simulada(ancho=40, alto=40, color=SUPERFICIE),
            _bloque_imagen_simulada(ancho=40, alto=40, color=SUPERFICIE),
        ],
        spacing=8,
        alignment=ft.MainAxisAlignment.END,
    )

    return ft.Container(
        content=ft.Row(
            controls=[
                ft.Column(
                    controls=[
                        texto_titulo,
                        ft.Container(height=8),
                        texto_subtitulo,
                        ft.Container(height=16),
                        btn_ver_ofertas,
                    ],
                    spacing=0,
                    expand=True,
                ),
                motivo,
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=SUPERFICIE,
        border_radius=RADIO_ESQUINA,
        padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL, vertical=24),
    )


def _fila_beneficios():
    beneficios = [
        ("Env\u00edo r\u00e1pido", "Recibe tu pedido en 24 a 72 horas.", ft.Icons.LOCAL_SHIPPING),
        ("Garant\u00eda", "Hasta 12 meses en productos seleccionados.", ft.Icons.VERIFIED),
        ("Pago seguro", "Tus compras est\u00e1n protegidas.", ft.Icons.PAYMENT),
        ("Soporte especializado", "Te ayudamos antes y despu\u00e9s de tu compra.", ft.Icons.HELP),
    ]

    tarjetas = []
    for titulo, descripcion, icono_nombre in beneficios:
        tarjeta = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Icon(icono_nombre, size=24, color=ACENTO_VIOLETA),
                        bgcolor=SUPERFICIE,
                        border_radius=10,
                        padding=12,
                    ),
                    ft.Container(width=16),
                    ft.Column(
                        controls=[
                            ft.Text(titulo, size=15, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL),
                            ft.Container(height=4),
                            ft.Text(descripcion, size=13, color=TEXTO_SECUNDARIO),
                        ],
                        spacing=0,
                        expand=True,
                    ),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0,
            ),
            bgcolor=SUPERFICIE_TARJETA,
            border_radius=RADIO_ESQUINA,
            padding=16,
        )
        tarjetas.append(tarjeta)

    return ft.Container(
        content=ft.Row(controls=tarjetas, wrap=True, spacing=12, run_spacing=12),
        padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL),
    )


# ============ Ensamblado de la p\u00e1gina ============

def build_app(page: ft.Page):
    page.title = "Tech Store"
    aplicar_tema(page, "Oscuro")
    page.bgcolor = FONDO_GENERAL
    page.padding = 0
    page.spacing = 0
    page.scroll = None

    carrito = Carrito()
    navegacion = {}
    botones_usados = {}
    contador_carrito = ft.Text("0", size=11, color=ft.Colors.ON_PRIMARY)
    etiqueta_tema = ft.Text("Tema: Oscuro", size=13, color=TEXTO_PRINCIPAL)

    def cambiar_tema(modo):
        aplicar_tema(page, modo)
        etiqueta_tema.value = f"Tema: {modo}"
        etiqueta_tema.update()
        page.update()

    def cerrar_panel_login(e=None):
        panel_dialogo.open = False
        panel_dialogo.update()

    panel_login = crear_panel_login(
        al_cerrar=cerrar_panel_login,
        al_iniciar_sesion=lambda usuario, password: None,
        al_crear_cuenta=lambda e=None: None,
    )
    panel_dialogo = panel_login["abrir"]()

    def abrir_panel_login(e=None):
        panel_dialogo.open = True
        panel_dialogo.update()

    panel_dialogo.open = False

    selector_tema = ft.PopupMenuButton(
        content=ft.Row(
            controls=[ft.Icon(ft.Icons.PALETTE, size=18, color=TEXTO_PRINCIPAL),
                      etiqueta_tema, ft.Icon(ft.Icons.ARROW_DROP_DOWN, size=18, color=TEXTO_SECUNDARIO)],
            spacing=4, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        items=[ft.PopupMenuItem(content=ft.Text(modo), on_click=lambda e, modo=modo: cambiar_tema(modo))
               for modo in MODOS_TEMA],
        tooltip="Cambiar modo de visualización",
    )
    fondo_carrito = ft.Container(
        visible=False,
        bgcolor="#99000000",
        on_click=lambda e: cerrar_carrito(e),
    )
    panel_carrito = ft.Container(
        visible=False,
        right=0,
        top=0,
        bottom=0,
        width=min(ANCHO_PANEL_CARRITO, page.width or ANCHO_PANEL_CARRITO),
        bgcolor=SUPERFICIE_TARJETA,
        padding=16,
    )

    def crear_accion(operacion, producto_id):
        def manejar(e):
            if operacion(producto_id):
                actualizar_carrito()
        return manejar

    def construir_panel():
        lineas, total = carrito.get_items()
        filas = []
        for linea in lineas:
            producto_id = linea["id"]
            cantidad = linea["cantidad"]
            quitar_una = carrito.eliminar if cantidad == 1 else carrito.decrementar
            filas.append(ft.Container(
                bgcolor=SUPERFICIE,
                border_radius=RADIO_ESQUINA,
                padding=12,
                content=ft.Column(
                    controls=[
                        ft.Text(linea["nombre"], size=16, weight=ft.FontWeight.BOLD,
                                color=TEXTO_PRINCIPAL),
                        ft.Text(f"Precio unitario: ${linea['precio']:,.2f}",
                                color=TEXTO_SECUNDARIO),
                        ft.Row(
                            controls=[
                                ft.IconButton(icon=ft.Icons.REMOVE, tooltip="Quitar una unidad",
                                              on_click=crear_accion(quitar_una, producto_id)),
                                ft.Text(str(cantidad), color=TEXTO_PRINCIPAL),
                                ft.IconButton(icon=ft.Icons.ADD, tooltip="Agregar una unidad",
                                              on_click=crear_accion(carrito.incrementar, producto_id)),
                                ft.Container(expand=True),
                                ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, tooltip="Eliminar producto",
                                              on_click=crear_accion(carrito.eliminar, producto_id)),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        ft.Text(f"Total del producto: ${linea['subtotal']:,.2f}",
                                weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL),
                    ],
                    spacing=4,
                ),
            ))
        lista = ft.Column(
            controls=filas or [ft.Text("El carrito está vacío.", color=TEXTO_SECUNDARIO)],
            scroll=ft.ScrollMode.AUTO,
            expand=True,
            spacing=12,
        )
        return ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text("Carrito de compras", size=20, weight=ft.FontWeight.BOLD,
                                color=TEXTO_PRINCIPAL, expand=True),
                        ft.TextButton("Cerrar", on_click=cerrar_carrito),
                    ],
                ),
                lista,
                ft.Container(height=1, bgcolor=BORDE_TENU),
                ft.Text(f"Cantidad total de productos: {carrito.contador}", color=TEXTO_PRINCIPAL),
                ft.Text(f"Monto total: ${total:,.2f}", size=18, weight=ft.FontWeight.BOLD,
                        color=TEXTO_PRINCIPAL),
            ],
            expand=True,
            spacing=12,
        )

    def actualizar_carrito():
        contador_carrito.value = str(carrito.contador)
        contador_carrito.update()
        for producto_id, botones in botones_usados.items():
            cantidad = carrito.obtener(producto_id) or 0
            texto = f"Agregar otra ({cantidad})" if cantidad else "Agregar al carrito"
            for boton in botones:
                if boton.content != texto:
                    boton.content = texto
                    boton.update()
        if panel_carrito.visible:
            panel_carrito.content = construir_panel()
            panel_carrito.update()

    def agregar_al_carrito(producto_id, boton):
        if carrito.agregar(producto_id):
            botones = botones_usados.setdefault(producto_id, [])
            if not any(existente is boton for existente in botones):
                botones.append(boton)
            actualizar_carrito()
            if not panel_carrito.visible:
                abrir_carrito(None)

    def abrir_carrito(e):
        panel_carrito.content = construir_panel()
        panel_carrito.visible = True
        fondo_carrito.visible = True
        fondo_carrito.update()
        panel_carrito.update()

    def cerrar_carrito(e):
        panel_carrito.visible = False
        fondo_carrito.visible = False
        panel_carrito.update()
        fondo_carrito.update()

    def ajustar_panel(e):
        panel_carrito.width = min(ANCHO_PANEL_CARRITO, page.width or ANCHO_PANEL_CARRITO)
        panel_carrito.update()

    page.on_resize = ajustar_panel

    contenido = ft.Column(
        controls=[],
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        spacing=0,
    )

    inicio_secciones = []
    seccion_filtrada = ft.Container(visible=False, padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL))

    def actualizar_navegacion(seleccion):
        for nombre, etiqueta in navegacion.items():
            if nombre in ("Inicio", "Productos", "Ofertas", "Gaming", "Marcas", "Ayuda"):
                etiqueta.color = ACENTO_VIOLETA if nombre == seleccion else TEXTO_SECUNDARIO
                etiqueta.weight = ft.FontWeight.BOLD if nombre == seleccion else ft.FontWeight.NORMAL
                etiqueta.update()

    def mostrar_inicio():
        for seccion in inicio_secciones:
            seccion.visible = True
            seccion.update()
        seccion_filtrada.visible = False
        seccion_filtrada.update()

    async def ir_inicio(e=None):
        mostrar_inicio()
        actualizar_navegacion("Inicio")
        await contenido.scroll_to(offset=0, duration=300)

    async def ir_a_todos_los_productos(e=None):
        mostrar_inicio()
        actualizar_navegacion("Productos")
        await contenido.scroll_to(scroll_key=ft.ScrollKey(CLAVE_SECCION_TODOS), duration=500)

    async def mostrar_productos_filtrados(titulo, productos, mensaje, seleccion):
        tarjetas = [_tarjeta_producto(p, agregar_al_carrito) for p in productos]
        seccion_filtrada.content = ft.Column(
            controls=[
                ft.Row(controls=[
                    ft.Text(titulo, size=20, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL, expand=True),
                    ft.TextButton("Quitar filtro", on_click=ir_a_todos_los_productos),
                ]),
                ft.Container(height=16),
                ft.Row(controls=tarjetas, wrap=True, spacing=ESPACIADO_CUADRICULA,
                       run_spacing=ESPACIADO_CUADRICULA) if tarjetas else
                ft.Text(mensaje, color=TEXTO_SECUNDARIO),
            ],
            spacing=0,
        )
        await mostrar_seccion_filtrada(seleccion)

    async def mostrar_seccion_filtrada(seleccion):
        for seccion in inicio_secciones:
            seccion.visible = False
            seccion.update()
        seccion_filtrada.visible = True
        seccion_filtrada.update()
        actualizar_navegacion(seleccion)
        await contenido.scroll_to(offset=0, duration=300)

    async def ir_a_mi_cuenta(e=None):
        abrir_panel_login()
        tarjeta = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row(controls=[
                        ft.Text("Mi cuenta", size=22, weight=ft.FontWeight.BOLD,
                                color=TEXTO_PRINCIPAL, expand=True),
                        ft.TextButton("Cerrar", icon=ft.Icons.CLOSE, on_click=ir_inicio),
                    ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
                    ft.Container(height=1, bgcolor=BORDE_TENU),
                    ft.Container(height=12),
                    ft.Icon(ft.Icons.PERSON, size=48, color=ACENTO_VIOLETA),
                    ft.Text("Tu cuenta de Tech Store", size=18, weight=ft.FontWeight.BOLD,
                            color=TEXTO_PRINCIPAL),
                    ft.Text("Aquí podrás consultar la información de tu cuenta cuando esté disponible.",
                            color=TEXTO_SECUNDARIO, text_align=ft.TextAlign.CENTER),
                ],
                spacing=12,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            width=420,
            bgcolor=SUPERFICIE_TARJETA,
            border_radius=RADIO_ESQUINA,
            padding=24,
        )
        seccion_filtrada.content = ft.Row(
            controls=[tarjeta], alignment=ft.MainAxisAlignment.CENTER,
        )
        await mostrar_seccion_filtrada("Mi cuenta")

    async def ir_a_ayuda(e=None):
        redes = [
            ft.TextButton(nombre, url=url) if url else
            ft.Text(nombre + " · Perfil pendiente de configurar", color=TEXTO_SECUNDARIO)
            for nombre, url in REDES_SOCIALES.items()
        ]
        seccion_filtrada.content = ft.Column(
            controls=[
                ft.Row(controls=[
                    ft.Text("Ayuda", size=20, weight=ft.FontWeight.BOLD, color=TEXTO_PRINCIPAL, expand=True),
                    ft.TextButton("Volver a Inicio", on_click=ir_inicio),
                ]),
                ft.Container(height=16),
                ft.Text("Sobre Tech Store", size=18, weight=ft.FontWeight.BOLD, color=ACENTO_VIOLETA),
                ft.Text("Somos una empresa dedicada a la venta de productos de tecnología.", color=TEXTO_PRINCIPAL),
                ft.Container(height=ESPACIADO_SECCION),
                ft.Text("Contacto", size=18, weight=ft.FontWeight.BOLD, color=ACENTO_VIOLETA),
                ft.Text("Dirección física: Cartago, Costa Rica", color=TEXTO_PRINCIPAL),
                ft.TextButton("Teléfono: 25252525", url="tel:+50625252525"),
                ft.TextButton("Correo: servicioalcliente@TechStore.com", url="mailto:servicioalcliente@TechStore.com"),
                ft.TextButton("WhatsApp: 87878787", url="https://wa.me/50687878787"),
                ft.Container(height=ESPACIADO_SECCION),
                ft.Text("Redes sociales", size=18, weight=ft.FontWeight.BOLD, color=ACENTO_VIOLETA),
                *redes,
            ],
            spacing=8,
        )
        await mostrar_seccion_filtrada("Ayuda")

    async def buscar_en_catalogo(consulta):
        consulta = consulta.strip()
        if not consulta:
            await ir_a_todos_los_productos()
            return
        await mostrar_productos_filtrados(
            f"Resultados para: {consulta}", buscar_productos(consulta),
            "No se encontraron productos para esta busqueda.", "Productos",
        )

    async def filtrar_categoria(categoria):
        await mostrar_productos_filtrados(
            categoria, obtener_productos_por_categoria(categoria),
            "Todavía no hay productos en esta categoría.", "Productos",
        )

    async def mostrar_todas_las_marcas(e=None):
        controles = [
            ft.Row(controls=[
                ft.Text("Todas las marcas", size=20, weight=ft.FontWeight.BOLD,
                        color=TEXTO_PRINCIPAL, expand=True),
                ft.TextButton("Ver todos los productos", on_click=ir_a_todos_los_productos),
            ]),
        ]
        for marca, productos in obtener_productos_agrupados_por_marca().items():
            controles.extend([
                ft.Container(height=ESPACIADO_SECCION),
                ft.Text(marca, size=18, weight=ft.FontWeight.BOLD, color=ACENTO_VIOLETA),
                ft.Container(height=16),
                ft.Row(controls=[_tarjeta_producto(p, agregar_al_carrito) for p in productos],
                       wrap=True, spacing=ESPACIADO_CUADRICULA, run_spacing=ESPACIADO_CUADRICULA),
            ])
        seccion_filtrada.content = ft.Column(controls=controles, spacing=0)
        await mostrar_seccion_filtrada("Marcas")

    async def filtrar_marca(marca):
        await mostrar_productos_filtrados(
            marca, obtener_productos_por_marca(marca),
            "Todavía no hay productos de esta marca.", "Marcas",
        )

    async def ir_a_gaming(e=None):
        await mostrar_productos_filtrados(
            "Gaming", obtener_productos_por_categoria("Gaming"),
            "Todavía no hay productos relacionados con Gaming.", "Gaming",
        )

    async def ir_a_ofertas(e=None):
        await mostrar_productos_filtrados(
            "Ofertas", obtener_productos_en_oferta(),
            "No hay ofertas disponibles por el momento.", "Ofertas",
        )

    inicio_secciones = [
        _fila_categorias(filtrar_categoria),
        ft.Container(height=ESPACIADO_SECCION),
        _productos_destacados(agregar_al_carrito, al_ver_todos=ir_a_todos_los_productos),
        ft.Container(height=ESPACIADO_SECCION),
        _todos_los_productos(agregar_al_carrito),
        ft.Container(height=ESPACIADO_SECCION),
        _banner_ofertas(ir_a_ofertas),
        ft.Container(height=ESPACIADO_SECCION),
        _fila_beneficios(),
        ft.Container(height=ESPACIADO_SECCION),
    ]
    contenido.controls = [
        _encabezado(contador_carrito, abrir_carrito, ir_inicio, ir_a_todos_los_productos,
                    filtrar_categoria, ir_a_ofertas, ir_a_gaming, filtrar_marca, mostrar_todas_las_marcas, ir_a_ayuda, abrir_panel_login, buscar_en_catalogo, navegacion, selector_tema),
        ft.Container(height=ESPACIADO_SECCION),
        _banner_principal(ir_a_todos_los_productos, ir_a_ofertas),
        ft.Container(height=ESPACIADO_SECCION),
        seccion_filtrada,
        *inicio_secciones,
    ]

    page.add(ft.Stack(
        controls=[contenido, fondo_carrito, panel_carrito, panel_dialogo],
        fit=ft.StackFit.EXPAND,
        expand=True,
    ))
