import plotly.graph_objects as go
import numpy as np
import datetime
import pytz

def get_coords(deg, length, center=(0,0)):
    rad = np.deg2rad(deg - 90)
    return center[0] + length * np.cos(-rad), center[1] + length * np.sin(-rad)

def get_polygon_coords(deg, length, base_width, tip_width=0.0, center=(0,0), tail_ratio=0.15):
    rad = np.deg2rad(deg - 90)
    rad_perp = rad + np.pi/2
    
    tx1 = center[0] + length * np.cos(-rad) + tip_width * np.cos(-rad_perp)
    ty1 = center[1] + length * np.sin(-rad) + tip_width * np.sin(-rad_perp)
    tx2 = center[0] + length * np.cos(-rad) - tip_width * np.cos(-rad_perp)
    ty2 = center[1] + length * np.sin(-rad) - tip_width * np.sin(-rad_perp)
    
    bx1 = center[0] + base_width * np.cos(-rad_perp)
    by1 = center[1] + base_width * np.sin(-rad_perp)
    bx2 = center[0] - base_width * np.cos(-rad_perp)
    by2 = center[1] - base_width * np.sin(-rad_perp)
    
    tail_len = length * tail_ratio
    tail_x = center[0] - tail_len * np.cos(-rad)
    tail_y = center[1] - tail_len * np.sin(-rad)
    
    return [bx1, tx1, tx2, bx2, tail_x, bx1], [by1, ty1, ty2, by2, tail_y, by1]

def draw_circle(fig, radius, color, line_color, line_width, center=(0,0), dash='solid'):
    theta = np.linspace(0, 2*np.pi, 100)
    fig.add_trace(go.Scatter(
        x=center[0] + radius*np.cos(theta), y=center[1] + radius*np.sin(theta), 
        fill="toself" if color else "none", fillcolor=color,
        line=dict(color=line_color, width=line_width, dash=dash),
        hoverinfo='skip'
    ))

def create_analog_clock(style="Geneva Diver", timezone="Local"):
    if timezone == "Local":
        now = datetime.datetime.now()
    else:
        try:
            now = datetime.datetime.now(pytz.timezone(timezone))
        except:
            now = datetime.datetime.now()
        
    h = now.hour % 12
    m = now.minute
    s = now.second

    h_deg = (h + m/60 + s/3600) * 30
    m_deg = (m + s/60) * 6
    s_deg = s * 6 + now.microsecond / 1000000.0 * 6 # Sweeping seconds

    fig = go.Figure()

    # Base setup
    if style == "Geneva Diver": # Rolex Submariner style
        # Bezel
        draw_circle(fig, 1.25, "#000000", "#c0c0c0", 4) # Outer bezel edge
        draw_circle(fig, 1.1, "#111111", "#c0c0c0", 2)  # Inner bezel edge
        
        # Bezel markings
        for i in range(60):
            angle = i * 6
            if i % 5 == 0:
                if i == 0: # Triangle at 12
                    fig.add_trace(go.Scatter(
                        x=[0, -0.05, 0.05, 0], y=[1.15, 1.22, 1.22, 1.15],
                        fill="toself", fillcolor="#ffffff", line=dict(color="#c0c0c0", width=1), hoverinfo='skip'
                    ))
                else:
                    x0, y0 = get_coords(angle, 1.12)
                    x1, y1 = get_coords(angle, 1.23)
                    fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode='lines', line=dict(color="#ffffff", width=4), hoverinfo='skip'))
            elif i < 15: # Minute markers for first 15 mins
                x0, y0 = get_coords(angle, 1.15)
                x1, y1 = get_coords(angle, 1.20)
                fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode='lines', line=dict(color="#ffffff", width=1), hoverinfo='skip'))

        # Dial
        draw_circle(fig, 1.1, "#1a1a1a", "#333333", 1)
        
        # Indices (Luminescent dots)
        for i in range(1, 13):
            angle = i * 30
            tx, ty = get_coords(angle, 0.9)
            if i in [3, 6, 9]: # Rectangles
                rx, ry = get_polygon_coords(angle, 0.95, 0.04, 0.04, tail_ratio=-0.85)
                fig.add_trace(go.Scatter(x=rx, y=ry, fill="toself", fillcolor="#d4f0df", line=dict(color="#c0c0c0", width=2), hoverinfo='skip'))
            elif i == 12: # Triangle
                fig.add_trace(go.Scatter(
                    x=[0, -0.08, 0.08, 0], y=[0.75, 0.95, 0.95, 0.75],
                    fill="toself", fillcolor="#d4f0df", line=dict(color="#c0c0c0", width=2), hoverinfo='skip'
                ))
            else: # Circles
                draw_circle(fig, 0.06, "#d4f0df", "#c0c0c0", 2, center=(tx, ty))
                
        # Minute ticks
        for i in range(60):
            if i % 5 != 0:
                x0, y0 = get_coords(i*6, 1.05)
                x1, y1 = get_coords(i*6, 1.08)
                fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode='lines', line=dict(color="#888888", width=1), hoverinfo='skip'))

        # Hands
        # Hour (Mercedes style - simulated with a circle)
        hx, hy = get_polygon_coords(h_deg, 0.55, 0.03, 0.01)
        fig.add_trace(go.Scatter(x=hx, y=hy, fill="toself", fillcolor="#c0c0c0", line=dict(width=0), hoverinfo='skip'))
        mcx, mcy = get_coords(h_deg, 0.45)
        draw_circle(fig, 0.08, "#1a1a1a", "#c0c0c0", 2, center=(mcx, mcy)) # Mercedes circle
        
        # Minute hand (Sword)
        mx, my = get_polygon_coords(m_deg, 0.9, 0.03, 0.01)
        fig.add_trace(go.Scatter(x=mx, y=my, fill="toself", fillcolor="#c0c0c0", line=dict(width=0), hoverinfo='skip'))
        # Inner lume for minute
        mxi, myi = get_polygon_coords(m_deg, 0.85, 0.015, 0.005, tail_ratio=0)
        fig.add_trace(go.Scatter(x=mxi, y=myi, fill="toself", fillcolor="#d4f0df", line=dict(width=0), hoverinfo='skip'))

        # Second hand (Lollipop)
        sx, sy = get_coords(s_deg, 0.95)
        fig.add_trace(go.Scatter(x=[0, sx], y=[0, sy], mode='lines', line=dict(color="#c0c0c0", width=2), hoverinfo='skip'))
        lcx, lcy = get_coords(s_deg, 0.75)
        draw_circle(fig, 0.04, "#d4f0df", "#c0c0c0", 1, center=(lcx, lcy))

    elif style == "Lunar Chrono": # Omega Speedmaster style
        # Black tachymeter bezel
        draw_circle(fig, 1.25, "#111111", "#c0c0c0", 2)
        draw_circle(fig, 1.1, "#1a1a1a", "#333333", 1) # Dial
        
        # Chronograph subdials
        draw_circle(fig, 0.25, "#111111", "#333333", 1, center=(-0.5, 0)) # 9 o'clock
        draw_circle(fig, 0.25, "#111111", "#333333", 1, center=(0.5, 0))  # 3 o'clock
        draw_circle(fig, 0.25, "#111111", "#333333", 1, center=(0, -0.5)) # 6 o'clock
        
        # Subdial hands
        sh1x, sh1y = get_coords(s_deg*2, 0.2, center=(-0.5, 0))
        fig.add_trace(go.Scatter(x=[-0.5, sh1x], y=[0, sh1y], mode='lines', line=dict(color="#ffffff", width=1), hoverinfo='skip'))
        sh2x, sh2y = get_coords(m_deg*2, 0.2, center=(0.5, 0))
        fig.add_trace(go.Scatter(x=[0.5, sh2x], y=[0, sh2y], mode='lines', line=dict(color="#ffffff", width=1), hoverinfo='skip'))
        sh3x, sh3y = get_coords(h_deg*2, 0.2, center=(0, -0.5))
        fig.add_trace(go.Scatter(x=[0, sh3x], y=[-0.5, sh3y], mode='lines', line=dict(color="#ffffff", width=1), hoverinfo='skip'))

        # Dial Ticks
        for i in range(60):
            is_major = i % 5 == 0
            x0, y0 = get_coords(i*6, 1.02 if is_major else 1.05)
            x1, y1 = get_coords(i*6, 1.08)
            fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode='lines', line=dict(color="#ffffff", width=3 if is_major else 1), hoverinfo='skip'))

        # Lume indices
        for i in range(1, 13):
            if i not in [3, 6, 9]: # Skip where subdials are
                tx, ty = get_coords(i*30, 0.95)
                fig.add_trace(go.Scatter(x=[tx], y=[ty], mode='markers', marker=dict(color="#d4f0df", size=6), hoverinfo='skip'))

        # Hands (Baton)
        hx, hy = get_polygon_coords(h_deg, 0.6, 0.03, 0.03)
        fig.add_trace(go.Scatter(x=hx, y=hy, fill="toself", fillcolor="#ffffff", line=dict(width=0), hoverinfo='skip'))
        mx, my = get_polygon_coords(m_deg, 0.95, 0.025, 0.025)
        fig.add_trace(go.Scatter(x=mx, y=my, fill="toself", fillcolor="#ffffff", line=dict(width=0), hoverinfo='skip'))
        
        # Chrono sweep second (Arrow tip)
        sx, sy = get_coords(s_deg, 1.05)
        fig.add_trace(go.Scatter(x=[0, sx], y=[0, sy], mode='lines', line=dict(color="#ffffff", width=1.5), hoverinfo='skip'))
        # Arrow tip
        atx, aty = get_polygon_coords(s_deg, 1.05, 0.04, 0.0, tail_ratio=-0.95)
        fig.add_trace(go.Scatter(x=atx, y=aty, fill="toself", fillcolor="#ffffff", line=dict(width=0), hoverinfo='skip'))

    elif style == "Royal Octagon": # AP Royal Oak style
        # Octagonal Bezel
        angles = np.linspace(22.5, 382.5, 9)
        bx = [1.25 * np.cos(np.deg2rad(a)) for a in angles]
        by = [1.25 * np.sin(np.deg2rad(a)) for a in angles]
        fig.add_trace(go.Scatter(x=bx, y=by, fill="toself", fillcolor="#d9d9d9", line=dict(color="#888888", width=3), hoverinfo='skip'))
        
        # Inner round dial
        draw_circle(fig, 1.0, "#1c2b36", "#888888", 2)
        
        # Screws in bezel
        for a in angles[:-1]:
            cx, cy = 1.13 * np.cos(np.deg2rad(a)), 1.13 * np.sin(np.deg2rad(a))
            draw_circle(fig, 0.04, "#ffffff", "#888888", 1, center=(cx, cy))

        # Tapisserie dial (Grid)
        grid_lines = np.linspace(-0.95, 0.95, 20)
        for gl in grid_lines:
            span = np.sqrt(max(0, 0.95**2 - gl**2))
            fig.add_trace(go.Scatter(x=[-span, span], y=[gl, gl], mode='lines', line=dict(color="#2a3d4a", width=1), hoverinfo='skip'))
            fig.add_trace(go.Scatter(x=[gl, gl], y=[-span, span], mode='lines', line=dict(color="#2a3d4a", width=1), hoverinfo='skip'))

        # Indices (Double at 12)
        for i in range(1, 13):
            angle = i * 30
            if i == 12:
                rx1, ry1 = get_polygon_coords(angle, 0.9, 0.02, 0.02, center=(-0.04, 0), tail_ratio=-0.7)
                rx2, ry2 = get_polygon_coords(angle, 0.9, 0.02, 0.02, center=(0.04, 0), tail_ratio=-0.7)
                fig.add_trace(go.Scatter(x=rx1, y=ry1, fill="toself", fillcolor="#ffffff", line=dict(color="#d9d9d9", width=1), hoverinfo='skip'))
                fig.add_trace(go.Scatter(x=rx2, y=ry2, fill="toself", fillcolor="#ffffff", line=dict(color="#d9d9d9", width=1), hoverinfo='skip'))
            else:
                rx, ry = get_polygon_coords(angle, 0.9, 0.025, 0.025, tail_ratio=-0.8)
                fig.add_trace(go.Scatter(x=rx, y=ry, fill="toself", fillcolor="#ffffff", line=dict(color="#d9d9d9", width=1), hoverinfo='skip'))

        # Hands (Baton)
        hx, hy = get_polygon_coords(h_deg, 0.6, 0.035, 0.035)
        fig.add_trace(go.Scatter(x=hx, y=hy, fill="toself", fillcolor="#ffffff", line=dict(color="#d9d9d9", width=1), hoverinfo='skip'))
        mx, my = get_polygon_coords(m_deg, 0.9, 0.025, 0.025)
        fig.add_trace(go.Scatter(x=mx, y=my, fill="toself", fillcolor="#ffffff", line=dict(color="#d9d9d9", width=1), hoverinfo='skip'))

    elif style == "Calatrava Elegance": # Patek style
        # Thin gold bezel
        draw_circle(fig, 1.2, "#fdfbf7", "#d4af37", 6)
        draw_circle(fig, 1.15, "#ffffff", "#e0e0e0", 1) # Dial
        
        # Roman Numerals
        roman_nums = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
        for i in range(1, 13):
            if i != 6: # Leave space for sub-seconds
                tx, ty = get_coords(i*30, 0.95)
                fig.add_trace(go.Scatter(
                    x=[tx], y=[ty], mode='text', text=[roman_nums[i%12]], 
                    textfont=dict(color="#000000", size=26, family="Georgia", weight="normal"), hoverinfo='skip'
                ))

        # Sub-seconds at 6 o'clock
        draw_circle(fig, 0.3, "#f9f9f9", "#e0e0e0", 1, center=(0, -0.6))
        for i in range(12):
            x0, y0 = get_coords(i*30, 0.25, center=(0, -0.6))
            x1, y1 = get_coords(i*30, 0.3, center=(0, -0.6))
            fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode='lines', line=dict(color="#000000", width=1), hoverinfo='skip'))
        
        # Sub-seconds hand
        ssx, ssy = get_coords(s_deg, 0.25, center=(0, -0.6))
        fig.add_trace(go.Scatter(x=[0, ssx], y=[-0.6, ssy], mode='lines', line=dict(color="#000000", width=1), hoverinfo='skip'))

        # Leaf Hands (Feuille)
        h_rad = np.deg2rad(h_deg - 90)
        h_rad_perp = h_rad + np.pi/2
        hx = [0, 0.08*np.cos(-h_rad_perp), 0.55*np.cos(-h_rad), -0.08*np.cos(-h_rad_perp), 0]
        hy = [0, 0.08*np.sin(-h_rad_perp), 0.55*np.sin(-h_rad), -0.08*np.sin(-h_rad_perp), 0]
        fig.add_trace(go.Scatter(x=hx, y=hy, fill="toself", fillcolor="#000000", line=dict(width=0), hoverinfo='skip'))
        
        m_rad = np.deg2rad(m_deg - 90)
        m_rad_perp = m_rad + np.pi/2
        mx = [0, 0.06*np.cos(-m_rad_perp), 0.9*np.cos(-m_rad), -0.06*np.cos(-m_rad_perp), 0]
        my = [0, 0.06*np.sin(-m_rad_perp), 0.9*np.sin(-m_rad), -0.06*np.sin(-m_rad_perp), 0]
        fig.add_trace(go.Scatter(x=mx, y=my, fill="toself", fillcolor="#000000", line=dict(width=0), hoverinfo='skip'))

    elif style == "Aero Instrument": # Bell & Ross style
        # Square case
        fig.add_trace(go.Scatter(
            x=[-1.25, 1.25, 1.25, -1.25, -1.25], y=[-1.25, -1.25, 1.25, 1.25, -1.25],
            fill="toself", fillcolor="#1a1a1a", line=dict(color="#333333", width=2), hoverinfo='skip'
        ))
        
        # Screws in corners
        for cx, cy in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
            draw_circle(fig, 0.06, "#333333", "#555555", 1, center=(cx, cy))
            fig.add_trace(go.Scatter(x=[cx-0.04, cx+0.04], y=[cy-0.04, cy+0.04], mode='lines', line=dict(color="#111111", width=2), hoverinfo='skip'))

        # Round dial
        draw_circle(fig, 1.0, "#000000", "#333333", 2)
        
        # Huge Numbers & Marks
        for i in range(1, 13):
            angle = i * 30
            if i in [3, 6, 9, 12]:
                tx, ty = get_coords(angle, 0.7)
                fig.add_trace(go.Scatter(
                    x=[tx], y=[ty], mode='text', text=[str(i)], 
                    textfont=dict(color="#ffffff", size=56, family="Outfit", weight="bold"), hoverinfo='skip'
                ))
            else:
                x0, y0 = get_coords(angle, 0.85)
                x1, y1 = get_coords(angle, 0.95)
                fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode='lines', line=dict(color="#ffffff", width=8), hoverinfo='skip'))

        # Sword Hands
        hx, hy = get_polygon_coords(h_deg, 0.55, 0.08, 0.01, tail_ratio=0.2)
        fig.add_trace(go.Scatter(x=hx, y=hy, fill="toself", fillcolor="#ffffff", line=dict(color="#000000", width=2), hoverinfo='skip'))
        mx, my = get_polygon_coords(m_deg, 0.9, 0.06, 0.01, tail_ratio=0.2)
        fig.add_trace(go.Scatter(x=mx, y=my, fill="toself", fillcolor="#ffffff", line=dict(color="#000000", width=2), hoverinfo='skip'))
        
        # Second Hand
        sx, sy = get_coords(s_deg, 0.95)
        fig.add_trace(go.Scatter(x=[0, sx], y=[0, sy], mode='lines', line=dict(color="#ff0000", width=2), hoverinfo='skip'))

    # Center dot
    draw_circle(fig, 0.03, "#000000", "#ffffff", 1)

    # Force strict bounding box to prevent trembling/shifting
    fig.add_trace(go.Scatter(x=[-1.4, 1.4, -1.4, 1.4], y=[-1.4, -1.4, 1.4, 1.4], 
                             mode='markers', marker=dict(color='rgba(0,0,0,0)', size=1), hoverinfo='skip'))

    # Final Layout Optimization
    fig.update_layout(
        showlegend=False,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, zeroline=False, visible=False, range=[-1.4, 1.4], fixedrange=True),
        yaxis=dict(showgrid=False, zeroline=False, visible=False, range=[-1.4, 1.4], fixedrange=True, scaleanchor="x", scaleratio=1),
        width=650,
        height=650,
        margin=dict(l=0, r=0, t=0, b=0),
        uirevision="constant"
    )

    return fig
