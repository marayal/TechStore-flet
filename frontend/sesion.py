import flet as ft

# ============ Configuración editable del panel de inicio de sesión ============
ANCHO_PANEL = 380
FONDO_PANEL = "#FFFFFF"
FONDO_BOTON = "#D92626"
TEXTO_FONDO_BOTON = "#FFFFFF"
BORDE_SUAVE = "#E6E6E6"
TEXTO_PRIMARIO = "#1A1A1A"
TEXTO_SECUNDARIO = "#5A5A5A"
RADIO_INPUT = 12


def crear_panel_login(al_cerrar, al_iniciar_sesion, al_crear_cuenta=None):
    """Crea el diálogo de inicio de sesión y devuelve funciones para abrirlo/cerrarlo."""
    campo_usuario = ft.TextField(
        hint_text="Nombre de usuario o correo electrónico",
        border=ft.Border.all(1, BORDE_SUAVE),
        border_radius=RADIO_INPUT,
        filled=True,
        bgcolor="#FAFAFA",
        content_padding=ft.Padding.symmetric(horizontal=16, vertical=16),
    )
    campo_password = ft.TextField(
        hint_text="Contraseña",
        password=True,
        can_reveal_password=True,
        border=ft.Border.all(1, BORDE_SUAVE),
        border_radius=RADIO_INPUT,
        filled=True,
        bgcolor="#FAFAFA",
        content_padding=ft.Padding.symmetric(horizontal=16, vertical=16),
    )
    recuerdame = ft.Checkbox(
        label="Recuérdame",
        label_style=ft.TextStyle(color=TEXTO_SECUNDARIO, size=13),
    )
    mensaje_error = ft.Text("", size=12, color="#D92626", visible=False)

    def validar_y_enviar(e=None):
        usuario = (campo_usuario.value or "").strip()
        password = campo_password.value or ""
        if not usuario or not password:
            mensaje_error.value = "Complete todos los campos para iniciar sesión."
            mensaje_error.visible = True
            mensaje_error.update()
            return
        mensaje_error.visible = False
        mensaje_error.update()
        al_iniciar_sesion(usuario, password)

    campo_usuario.on_submit = validar_y_enviar
    campo_password.on_submit = validar_y_enviar

    boton_login = ft.FilledButton(
        "LOG IN",
        on_click=validar_y_enviar,
        style=ft.ButtonStyle(
            bgcolor=FONDO_BOTON,
            color=TEXTO_FONDO_BOTON,
            text_style=ft.TextStyle(weight=ft.FontWeight.BOLD, letter_spacing=1.5),
            shape=ft.StadiumBorder(),
            padding=ft.Padding.symmetric(horizontal=16, vertical=18),
        ),
    )

    fila_formulario = ft.Column(
        controls=[
            ft.Text("Nombre de usuario o correo electrónico *", size=13, weight=ft.FontWeight.W_600, color=TEXTO_PRIMARIO),
            campo_usuario,
            ft.Text("Contraseña *", size=13, weight=ft.FontWeight.W_600, color=TEXTO_PRIMARIO),
            campo_password,
            mensaje_error,
            boton_login,
        ],
        spacing=8,
    )

    fila_inferior = ft.Row(
        controls=[
            recuerdame,
            ft.Container(expand=True),
            ft.TextButton(
                "¿Olvidaste tu contraseña?",
                style=ft.ButtonStyle(
                    color=FONDO_BOTON,
                    text_style=ft.TextStyle(decoration=ft.TextDecoration.UNDERLINE),
                ),
                on_click=al_cerrar,
            ),
        ],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=8,
    )

    seccion_informacion = ft.Column(
        controls=[
            ft.Container(
                content=ft.Icon(ft.Icons.PERSON_OUTLINE, size=56, color="#C9C9C9"),
            ),
            ft.Container(height=12),
            ft.Text("¿No tienes cuenta todavía?", size=16, weight=ft.FontWeight.BOLD, color=TEXTO_PRIMARIO),
            ft.Container(height=4),
            ft.GestureDetector(
                content=ft.Text(
                    "CREAR UNA CUENTA",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color=FONDO_BOTON,
                ),
                on_tap=al_cerrar if al_crear_cuenta is None else al_crear_cuenta,
                mouse_cursor=ft.MouseCursor.CLICK,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0,
    )

    contenido_principal = ft.Column(
        controls=[
            ft.Container(
                content=ft.Column(
                    controls=[
                        fila_formulario,
                        ft.Container(height=12),
                        fila_inferior,
                    ],
                    spacing=8,
                ),
                padding=ft.Padding.symmetric(horizontal=24, vertical=20),
            ),
            ft.Container(height=1, bgcolor=BORDE_SUAVE),
            ft.Container(
                content=seccion_informacion,
                alignment=ft.Alignment.CENTER,
                padding=ft.Padding.symmetric(horizontal=24, vertical=28),
            ),
        ],
        spacing=0,
        expand=True,
    )

    def construir_dialogo():
        return ft.AlertDialog(
            modal=True,
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Container(
                                content=ft.Text(
                                    "Iniciar Sesión",
                                    size=22,
                                    weight=ft.FontWeight.BOLD,
                                    color=TEXTO_PRIMARIO,
                                ),
                                expand=True,
                            ),
                            ft.IconButton(
                                icon=ft.Icons.CLOSE,
                                icon_color=TEXTO_SECUNDARIO,
                                tooltip="Cerrar",
                                on_click=al_cerrar,
                            ),
                        ],
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    ft.Container(height=1, bgcolor=BORDE_SUAVE),
                    ft.Container(
                        content=contenido_principal,
                        padding=ft.Padding.symmetric(horizontal=24),
                    ),
                ],
                spacing=0,
            ),
            actions=[ft.TextButton("Cerrar", on_click=al_cerrar)],
        )

    def abrir():
        dialogo = construir_dialogo()
        try:
            dialogo.page
            dialogo.open = True
            dialogo.update()
        except RuntimeError:
            dialogo.open = True
        return dialogo

    return {
        "abrir": abrir,
        "campo_usuario": campo_usuario,
        "campo_password": campo_password,
        "recuerdame": recuerdame,
    }