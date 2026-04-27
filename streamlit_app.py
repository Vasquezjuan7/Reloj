import streamlit as st
import time
import datetime
import pytz

# Page configuration
st.set_page_config(page_title="Aura Clock - Premium Edition", layout="wide")

# Custom CSS for Premium Design & Dynamic Backgrounds
def apply_style(scene="Dark Matter"):
    backgrounds = {
        "Dark Matter": "radial-gradient(circle at 50% 0%, #2a2d3e 0%, #0d0f14 100%)",
        "Executive Suite": "linear-gradient(rgba(10,12,16,0.85), rgba(10,12,16,0.95)), url('https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&q=80&w=2000')",
        "Vintage Library": "linear-gradient(rgba(20,15,10,0.85), rgba(10,5,2,0.95)), url('https://images.unsplash.com/photo-1513519245088-0e12902e35a6?auto=format&fit=crop&q=80&w=2000')",
        "Neon Cyber": "linear-gradient(rgba(10,5,20,0.9), rgba(5,0,10,0.95)), url('https://images.unsplash.com/photo-1555680202-c86f0e12f086?auto=format&fit=crop&q=80&w=2000')"
    }
    
    bg = backgrounds.get(scene, backgrounds["Dark Matter"])
    
    st.markdown(f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;500;800;900&family=JetBrains+Mono:wght@700;800&family=Inter:wght@400;600&display=swap');
        
        .stApp {{
            background: {bg};
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            transition: background 1s cubic-bezier(0.4, 0, 0.2, 1);
        }}
        
        /* Premium Glassmorphism Container */
        .glass-panel {{
            background: rgba(255, 255, 255, 0.03);
            backdrop-filter: blur(30px);
            -webkit-backdrop-filter: blur(30px);
            border-radius: 40px;
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-top: 1px solid rgba(255, 255, 255, 0.15);
            padding: 60px 40px;
            box-shadow: 0 30px 80px rgba(0, 0, 0, 0.8), 
                        inset 0 1px 20px rgba(255, 255, 255, 0.02);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }}
        
        .glass-panel:hover {{
            box-shadow: 0 40px 100px rgba(0, 0, 0, 0.9), 
                        inset 0 1px 20px rgba(255, 255, 255, 0.05);
        }}

        /* Typography */
        .clock-title {{
            color: #ffffff;
            text-align: center;
            font-family: 'Outfit', sans-serif;
            font-weight: 900;
            font-size: 5rem;
            margin-bottom: 0.5rem;
            letter-spacing: -2px;
            background: linear-gradient(135deg, #ffffff 0%, #a0a5b0 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 10px 30px rgba(0,0,0,0.5);
            animation: fadeInDown 1s ease-out;
        }}
        
        .clock-subtitle {{
            text-align: center; 
            color: #8892b0; 
            margin-bottom: 4rem; 
            font-family: 'Outfit', sans-serif;
            font-weight: 500; 
            font-size: 1.2rem;
            letter-spacing: 6px;
            text-transform: uppercase;
            animation: fadeInUp 1s ease-out;
        }}

        /* Digital Time Display */
        .digital-time {{
            text-align: center;
            font-family: 'JetBrains Mono', monospace;
            font-size: 5rem;
            font-weight: 800;
            margin-top: 20px;
            letter-spacing: 2px;
            position: relative;
            z-index: 10;
        }}
        
        /* Streamlit overrides for premium feel */
        .stSelectbox label {{
            color: #a0a5b0 !important;
            font-family: 'Inter', sans-serif;
            font-size: 0.85rem !important;
            font-weight: 600;
            letter-spacing: 1px;
            text-transform: uppercase;
            margin-bottom: 8px;
        }}
        
        div[data-baseweb="select"] > div {{
            background-color: rgba(255, 255, 255, 0.05) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 12px !important;
            color: #fff !important;
            transition: all 0.2s ease;
        }}
        
        div[data-baseweb="select"] > div:hover {{
            background-color: rgba(255, 255, 255, 0.08) !important;
            border-color: rgba(255, 255, 255, 0.2) !important;
        }}

        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        header {{visibility: hidden;}}
        
        /* Animations */
        @keyframes fadeInDown {{
            from {{ opacity: 0; transform: translateY(-20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        @keyframes fadeInUp {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        </style>
        """, unsafe_allow_html=True)

def main():
    # Sidebar
    with st.sidebar:
        st.markdown("<h2 style='font-family: Outfit; font-weight: 800; color: #fff; letter-spacing: 1px;'>⚙️ CONTROL CENTER</h2>", unsafe_allow_html=True)
        st.markdown("<hr style='border-color: rgba(255,255,255,0.1); margin-bottom: 2rem;'>", unsafe_allow_html=True)
        selected_scene = st.selectbox("Environment Atmosphere", ["Dark Matter", "Executive Suite", "Vintage Library", "Neon Cyber"])
    
    apply_style(selected_scene)
    
    # Header
    st.markdown("<h1 class='clock-title'>AURA CHRONOS</h1>", unsafe_allow_html=True)
    st.markdown("<div class='clock-subtitle'>Professional Grade Horology</div>", unsafe_allow_html=True)

    # Main Layout
    _, col2, _ = st.columns([1, 2.5, 1])

    with col2:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        
        # Configuration Row
        c1, c2 = st.columns(2)
        with c1:
            style_list = ["Geneva Diver", "Lunar Chrono", "Royal Octagon", "Calatrava Elegance", "Aero Instrument"]
            selected_style = st.selectbox("Complication Style", style_list)
        with c2:
            common_timezones = [
                "Local", "UTC", "US/Eastern", "US/Pacific", "Europe/London", 
                "Europe/Paris", "Asia/Tokyo", "America/Bogota", "America/Mexico_City"
            ]
            selected_tz = st.selectbox("Temporal Sync", common_timezones)
        
        st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)
        
        # Inject the entire highly optimized HTML/JS Clock Component
        from src.ui.clock_svg import create_analog_clock_html
        import streamlit.components.v1 as components
        
        html_code = create_analog_clock_html(style=selected_style, timezone=selected_tz)
        components.html(html_code, height=750)
        
        st.markdown("</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
