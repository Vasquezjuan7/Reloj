import flet as ft
import flet.canvas as cv
import math

class AnalogClock(cv.Canvas):
    def __init__(self, size=300):
        super().__init__(width=size, height=size)
        self.size = size
        self.center = size / 2
        self.radius = size * 0.45
        self.current_theme = None

    def update_draw(self, h, m, s, theme):
        self.shapes.clear()
        self.current_theme = theme
        
        # 1. Outer Frame
        self.shapes.append(
            cv.Circle(
                self.center, self.center, self.radius,
                ft.Paint(
                    color="#1AFFFFFF", # 10% Opacity White
                    style=ft.PaintingStyle.STROKE,
                    stroke_width=2
                )
            )
        )

        # 2. Dial Marks
        if theme["marks"] != ft.Colors.TRANSPARENT:
            for i in range(12):
                angle = math.radians(i * 30 - 90)
                inner_r = self.radius * 0.88
                outer_r = self.radius * 0.98
                self.shapes.append(
                    cv.Line(
                        self.center + inner_r * math.cos(angle),
                        self.center + inner_r * math.sin(angle),
                        self.center + outer_r * math.cos(angle),
                        self.center + outer_r * math.sin(angle),
                        ft.Paint(color=theme["marks"], stroke_width=2)
                    )
                )

        # 3. Hour Hand
        h_angle = math.radians((h % 12 + m / 60) * 30 - 90)
        h_len = self.radius * 0.5
        self.shapes.append(
            cv.Line(
                self.center, self.center,
                self.center + h_len * math.cos(h_angle),
                self.center + h_len * math.sin(h_angle),
                ft.Paint(color=theme["hand_hour"], stroke_width=7, stroke_cap=ft.StrokeCap.ROUND)
            )
        )

        # 4. Minute Hand
        m_angle = math.radians(m * 6 - 90)
        m_len = self.radius * 0.75
        self.shapes.append(
            cv.Line(
                self.center, self.center,
                self.center + m_len * math.cos(m_angle),
                self.center + m_len * math.sin(m_angle),
                ft.Paint(color=theme["hand_min"], stroke_width=4, stroke_cap=ft.StrokeCap.ROUND)
            )
        )

        # 5. Second Hand
        s_angle = math.radians(s * 6 - 90)
        s_len = self.radius * 0.85
        self.shapes.append(
            cv.Line(
                self.center, self.center,
                self.center + s_len * math.cos(s_angle),
                self.center + s_len * math.sin(s_angle),
                ft.Paint(color=theme["hand_sec"], stroke_width=2, stroke_cap=ft.StrokeCap.ROUND)
            )
        )

        # 6. Center Hub
        self.shapes.append(
            cv.Circle(self.center, self.center, 6, ft.Paint(color=theme["pin"]))
        )
        self.shapes.append(
            cv.Circle(self.center, self.center, 2, ft.Paint(color=ft.Colors.WHITE))
        )
