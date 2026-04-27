import flet as ft
import time
import threading
from src.ui.clock import AnalogClock
from src.ui.controls import create_selectors
from src.logic.time_manager import TimeManager
from src.config.themes import THEMES, BACKGROUNDS

class AuraClockApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.current_theme_name = list(THEMES.keys())[0]
        self.current_bg_name = list(BACKGROUNDS.keys())[0]
        
        self.setup_page()
        self.create_ui()
        self.start_clock()

    def setup_page(self):
        self.page.title = "Aura Clock - Pro Architecture"
        self.page.theme_mode = ft.ThemeMode.DARK
        self.page.bgcolor = BACKGROUNDS[self.current_bg_name]
        self.page.window_width = 550
        self.page.window_height = 800
        self.page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.page.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.page.padding = 50

    def create_ui(self):
        # Header
        self.header = ft.Text(
            "AURA PRO",
            size=32,
            weight=ft.FontWeight.W_900,
            color=ft.Colors.WHITE,
        )

        # Clock Component
        self.clock_canvas = AnalogClock(size=320)
        self.clock_container = ft.Container(
            content=self.clock_canvas,
            padding=30,
            bgcolor="#08FFFFFF", # Approx 3% Opacity White
            border_radius=160,
            border=ft.border.all(1, "#14FFFFFF"), # Approx 8% Opacity White
            blur=ft.Blur(15, 15),
        )

        # Digital Display
        self.digital_display = ft.Text(
            "00:00:00",
            size=48,
            weight=ft.FontWeight.BOLD,
            color=THEMES[self.current_theme_name]["hand_sec"],
            font_family="Monospace"
        )

        # Selectors
        self.selectors = create_selectors(
            self.handle_theme_change,
            self.handle_bg_change
        )

        # Main Layout
        self.page.add(
            ft.Column(
                [
                    self.header,
                    self.clock_container,
                    self.digital_display,
                    ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                    self.selectors,
                    ft.Text("Professional Modular Architecture", size=10, color=ft.Colors.WHITE24)
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=30,
            )
        )

    def handle_theme_change(self, e):
        self.current_theme_name = e.data
        self.digital_display.color = THEMES[self.current_theme_name]["hand_sec"]
        self.page.update()

    def handle_bg_change(self, e):
        self.current_bg_name = e.data
        self.page.bgcolor = BACKGROUNDS[self.current_bg_name]
        self.page.update()

    def start_clock(self):
        def tick():
            while True:
                try:
                    now = TimeManager.get_current_time()
                    theme = THEMES[self.current_theme_name]
                    
                    # Update Canvas
                    self.clock_canvas.update_draw(now.hour, now.minute, now.second, theme)
                    
                    # Update Digital Display
                    self.digital_display.value = TimeManager.format_time(now)
                    
                    self.page.update()
                    time.sleep(0.2)
                except Exception as e:
                    print(f"Clock error: {e}")
                    break

        thread = threading.Thread(target=tick, daemon=True)
        thread.start()

def main(page: ft.Page):
    AuraClockApp(page)

if __name__ == "__main__":
    # Running in web browser mode as requested by user's environment
    ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8553)
