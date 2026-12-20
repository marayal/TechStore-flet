import flet as ft

# Colores editables de cada modo de visualización.
PALETAS = {
    "Oscuro": {
        "surface": "#090811", "surface_container_low": "#171522",
        "surface_container_high": "#211D2C", "on_surface": "#F5F2FA",
        "on_surface_variant": "#B8B2C4", "outline_variant": "#383044",
        "primary": "#B52CFF", "secondary": "#D43BFF",
        "on_primary": "#FFFFFF", "on_secondary": "#FFFFFF",
    },
    "Claro": {
        "surface": "#F7F7FA", "surface_container_low": "#EEEEF4",
        "surface_container_high": "#FFFFFF", "on_surface": "#171522",
        "on_surface_variant": "#514B5D", "outline_variant": "#C9C4D2",
        "primary": "#7824B5", "secondary": "#8926B5",
        "on_primary": "#FFFFFF", "on_secondary": "#FFFFFF",
    },
    "Negro OLED": {
        "surface": "#000000", "surface_container_low": "#0A0A0A",
        "surface_container_high": "#151515", "on_surface": "#FFFFFF",
        "on_surface_variant": "#BDBDBD", "outline_variant": "#333333",
        "primary": "#B52CFF", "secondary": "#D43BFF",
        "on_primary": "#FFFFFF", "on_secondary": "#FFFFFF",
    },
    "Tenue": {
        "surface": "#19232F", "surface_container_low": "#222E3C",
        "surface_container_high": "#2B3949", "on_surface": "#E5EAF1",
        "on_surface_variant": "#B6C3D1", "outline_variant": "#405165",
        "primary": "#AA72E8", "secondary": "#B586E8",
        "on_primary": "#171021", "on_secondary": "#171021",
    },
    "Sepia": {
        "surface": "#F5EAD3", "surface_container_low": "#EDE0C4",
        "surface_container_high": "#FFF3DC", "on_surface": "#382B1B",
        "on_surface_variant": "#64533C", "outline_variant": "#C7B591",
        "primary": "#79501D", "secondary": "#80551F",
        "on_primary": "#FFFFFF", "on_secondary": "#FFFFFF",
    },
}

MODOS_TEMA = ("Claro", "Oscuro", "Negro OLED", "Tenue", "Sepia", "Automático")


def crear_tema(nombre):
    colores = PALETAS[nombre]
    return ft.Theme(
        color_scheme=ft.ColorScheme(**colores),
        scaffold_bgcolor=colores["surface"],
        canvas_color=colores["surface_container_low"],
        card_bgcolor=colores["surface_container_high"],
    )


def aplicar_tema(page, modo):
    if modo == "Automático":
        page.theme = crear_tema("Claro")
        page.dark_theme = crear_tema("Oscuro")
        page.theme_mode = ft.ThemeMode.SYSTEM
    else:
        tema = crear_tema(modo)
        page.theme = tema
        page.dark_theme = tema
        page.theme_mode = ft.ThemeMode.LIGHT if modo in ("Claro", "Sepia") else ft.ThemeMode.DARK
