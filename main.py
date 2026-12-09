import flet as ft
from frontend.inicio import build_app


def main(page: ft.Page):
    build_app(page)


ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")
