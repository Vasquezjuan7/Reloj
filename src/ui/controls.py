import flet as ft
from src.config.themes import THEMES, BACKGROUNDS

def create_selectors(on_theme_change, on_bg_change):
    """Creates the dropdown menus for selecting theme and background."""
    
    theme_dropdown = ft.Dropdown(
        label="Clock Style",
        value=list(THEMES.keys())[0],
        options=[ft.dropdown.Option(k) for k in THEMES.keys()],
        width=200,
        on_change=on_theme_change,
        color=ft.Colors.WHITE,
        border_color=ft.Colors.WHITE24,
        focused_border_color=ft.Colors.CYAN_ACCENT,
    )

    bg_dropdown = ft.Dropdown(
        label="Environment",
        value=list(BACKGROUNDS.keys())[0],
        options=[ft.dropdown.Option(k) for k in BACKGROUNDS.keys()],
        width=200,
        on_change=on_bg_change,
        color=ft.Colors.WHITE,
        border_color=ft.Colors.WHITE24,
        focused_border_color=ft.Colors.CYAN_ACCENT,
    )

    return ft.Row(
        [theme_dropdown, bg_dropdown],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=20,
    )
