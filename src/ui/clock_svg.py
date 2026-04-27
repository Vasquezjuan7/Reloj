import datetime
import pytz

def create_analog_clock_html(style="Geneva Diver", timezone="Local"):
    
    # Determine Accent Color for Digital Clock based on style
    accents = {
        "Geneva Diver": ("#d4f0df", "rgba(212, 240, 223, 0.3)"), 
        "Lunar Chrono": ("#ffffff", "rgba(255, 255, 255, 0.2)"), 
        "Royal Octagon": ("#d9d9d9", "rgba(217, 217, 217, 0.3)"), 
        "Calatrava Elegance": ("#d4af37", "rgba(212, 175, 55, 0.3)"), 
        "Aero Instrument": ("#ff0000", "rgba(255, 0, 0, 0.4)")
    }
    color, shadow = accents.get(style, ("#ffffff", "rgba(255,255,255,0.2)"))
    glow_style = f"color: {color}; text-shadow: 0 0 20px {shadow}, 0 0 40px {shadow};"

    # 1. Base Styles & Filters
    html = f"""
    <div class="clock-wrapper">
        <div class="clock-container" id="clock-container">
            <svg viewBox="0 0 300 300" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <filter id="drop-shadow" x="-20%" y="-20%" width="140%" height="140%">
                        <feDropShadow dx="2" dy="5" stdDeviation="4" flood-color="#000000" flood-opacity="0.6"/>
                    </filter>
                    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
                        <feGaussianBlur stdDeviation="3" result="blur" />
                        <feComposite in="SourceGraphic" in2="blur" operator="over"/>
                    </filter>
                </defs>
    """

    # 2. Draw Watch Face based on style
    if style == "Geneva Diver":
        html += """
        <circle cx="150" cy="150" r="140" fill="#050505" stroke="#Silver" stroke-width="6" />
        <circle cx="150" cy="150" r="120" fill="#111" stroke="#333" stroke-width="2" />
        """
        for i in range(60):
            angle = i * 6
            if i % 5 == 0:
                if i == 0: 
                    html += f'<polygon points="150,15 140,35 160,35" fill="#fff" />'
                else:
                    html += f'<line x1="150" y1="15" x2="150" y2="35" stroke="#fff" stroke-width="4" transform="rotate({angle} 150 150)" />'
            elif i < 15:
                html += f'<line x1="150" y1="15" x2="150" y2="25" stroke="#fff" stroke-width="2" transform="rotate({angle} 150 150)" />'
        
        html += '<circle cx="150" cy="150" r="120" fill="#1a1a1a" />'
        
        for i in range(1, 13):
            angle = i * 30
            if i in [3, 6, 9]:
                html += f'<rect x="145" y="40" width="10" height="25" fill="#d4f0df" stroke="#Silver" stroke-width="2" transform="rotate({angle} 150 150)" />'
            elif i == 12:
                html += f'<polygon points="150,35 135,65 165,65" fill="#d4f0df" stroke="#Silver" stroke-width="2" />'
            else:
                html += f'<circle cx="150" cy="55" r="12" fill="#d4f0df" stroke="#Silver" stroke-width="2" transform="rotate({angle} 150 150)" />'
        
        html += """
        <g id="hour-hand" filter="url(#drop-shadow)">
            <line x1="150" y1="150" x2="150" y2="90" stroke="#Silver" stroke-width="6" stroke-linecap="round" />
            <circle cx="150" cy="95" r="10" fill="#1a1a1a" stroke="#Silver" stroke-width="3" />
            <path d="M 150 85 L 150 105 M 140 95 L 160 95" stroke="#Silver" stroke-width="2" />
        </g>
        <g id="minute-hand" filter="url(#drop-shadow)">
            <polygon points="146,150 150,40 154,150" fill="#Silver" />
            <polygon points="148,140 150,50 152,140" fill="#d4f0df" />
        </g>
        <g id="second-hand" filter="url(#drop-shadow)">
            <line x1="150" y1="170" x2="150" y2="35" stroke="#Silver" stroke-width="2" />
            <circle cx="150" cy="55" r="6" fill="#d4f0df" stroke="#Silver" stroke-width="2" />
        </g>
        """
        
    elif style == "Lunar Chrono":
        html += """
        <circle cx="150" cy="150" r="140" fill="#111" stroke="#555" stroke-width="4" />
        <circle cx="150" cy="150" r="125" fill="#1a1a1a" />
        
        <circle cx="90" cy="150" r="25" fill="#111" stroke="#333" stroke-width="1" />
        <line x1="90" y1="150" x2="90" y2="130" stroke="#fff" stroke-width="1.5" />
        
        <circle cx="210" cy="150" r="25" fill="#111" stroke="#333" stroke-width="1" />
        <line x1="210" y1="150" x2="210" y2="130" stroke="#fff" stroke-width="1.5" />
        
        <circle cx="150" cy="210" r="25" fill="#111" stroke="#333" stroke-width="1" />
        <line x1="150" y1="210" x2="150" y2="190" stroke="#fff" stroke-width="1.5" />
        """
        for i in range(60):
            is_major = i % 5 == 0
            angle = i * 6
            html += f'<line x1="150" y1="25" x2="150" y2="{"32" if is_major else "28"}" stroke="#fff" stroke-width="{"3" if is_major else "1"}" transform="rotate({angle} 150 150)" />'
        
        for i in range(1, 13):
            if i not in [3, 6, 9]:
                html += f'<rect x="147" y="35" width="6" height="18" fill="#d4f0df" transform="rotate({i*30} 150 150)" />'
                
        html += """
        <g id="hour-hand" filter="url(#drop-shadow)">
            <rect x="146" y="80" width="8" height="70" fill="#fff" />
        </g>
        <g id="minute-hand" filter="url(#drop-shadow)">
            <rect x="147" y="35" width="6" height="115" fill="#fff" />
        </g>
        <g id="second-hand" filter="url(#drop-shadow)">
            <line x1="150" y1="180" x2="150" y2="25" stroke="#fff" stroke-width="2" />
            <polygon points="146,45 150,25 154,45" fill="#fff" />
        </g>
        """
        
    elif style == "Royal Octagon":
        html += """
        <polygon points="150,10 249,51 290,150 249,249 150,290 51,249 10,150 51,51" fill="#d9d9d9" stroke="#888" stroke-width="4" />
        <circle cx="150" cy="150" r="120" fill="#1c2b36" />
        """
        for a in [22.5, 67.5, 112.5, 157.5, 202.5, 247.5, 292.5, 337.5]:
            html += f'<circle cx="150" cy="22" r="5" fill="#fff" stroke="#888" stroke-width="2" transform="rotate({a} 150 150)" />'
            
        for i in range(30, 271, 15):
            html += f'<line x1="{i}" y1="30" x2="{i}" y2="270" stroke="#2a3d4a" stroke-width="1" />'
            html += f'<line x1="30" y1="{i}" x2="270" y2="{i}" stroke="#2a3d4a" stroke-width="1" />'
            
        for i in range(1, 13):
            angle = i * 30
            if i == 12:
                html += f'<rect x="142" y="40" width="6" height="25" fill="#fff" stroke="#d9d9d9" stroke-width="1" transform="rotate({angle} 150 150)" />'
                html += f'<rect x="152" y="40" width="6" height="25" fill="#fff" stroke="#d9d9d9" stroke-width="1" transform="rotate({angle} 150 150)" />'
            else:
                html += f'<rect x="146" y="40" width="8" height="25" fill="#fff" stroke="#d9d9d9" stroke-width="1" transform="rotate({angle} 150 150)" />'

        html += """
        <g id="hour-hand" filter="url(#drop-shadow)">
            <rect x="145" y="80" width="10" height="70" fill="#fff" stroke="#d9d9d9" stroke-width="1" />
        </g>
        <g id="minute-hand" filter="url(#drop-shadow)">
            <rect x="146" y="40" width="8" height="110" fill="#fff" stroke="#d9d9d9" stroke-width="1" />
        </g>
        <g id="second-hand">
            <line x1="150" y1="150" x2="150" y2="150" stroke="transparent" />
        </g>
        """

    elif style == "Calatrava Elegance":
        html += """
        <circle cx="150" cy="150" r="140" fill="#fdfbf7" stroke="#d4af37" stroke-width="8" />
        <circle cx="150" cy="150" r="130" fill="#fff" stroke="#e0e0e0" stroke-width="1" />
        """
        roman_nums = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
        for i in range(1, 13):
            if i != 6:
                angle = i * 30
                html += f'<text x="150" y="45" font-family="Georgia" font-size="28" fill="#000" text-anchor="middle" alignment-baseline="middle" transform="rotate({angle} 150 150)">{roman_nums[i%12]}</text>'
        
        html += '<circle cx="150" cy="220" r="30" fill="#f9f9f9" stroke="#e0e0e0" stroke-width="1" />'
        for i in range(12):
            html += f'<line x1="150" y1="190" x2="150" y2="195" stroke="#000" stroke-width="1" transform="rotate({i*30} 150 220)" />'
            
        html += """
        <g id="sub-second-hand" filter="url(#drop-shadow)">
            <line x1="150" y1="220" x2="150" y2="195" stroke="#000" stroke-width="1" />
        </g>
        <g id="hour-hand" filter="url(#drop-shadow)">
            <path d="M 150 150 Q 140 120 150 70 Q 160 120 150 150" fill="#000" />
        </g>
        <g id="minute-hand" filter="url(#drop-shadow)">
            <path d="M 150 150 Q 143 100 150 30 Q 157 100 150 150" fill="#000" />
        </g>
        <g id="second-hand"></g>
        """

    elif style == "Aero Instrument":
        html += """
        <rect x="10" y="10" width="280" height="280" rx="20" fill="#1a1a1a" stroke="#333" stroke-width="4" />
        """
        for cx, cy in [(30, 30), (270, 30), (270, 270), (30, 270)]:
            html += f'<circle cx="{cx}" cy="{cy}" r="8" fill="#333" stroke="#555" stroke-width="2" />'
            html += f'<line x1="{cx-5}" y1="{cy-5}" x2="{cx+5}" y2="{cy+5}" stroke="#111" stroke-width="2" />'
            
        html += '<circle cx="150" cy="150" r="120" fill="#000" stroke="#333" stroke-width="3" />'
        for i in range(1, 13):
            angle = i * 30
            if i in [3, 6, 9, 12]:
                html += f"""
                <g transform="rotate({angle} 150 150)">
                    <text x="150" y="65" font-family="Outfit, sans-serif" font-size="50" font-weight="bold" fill="#fff" text-anchor="middle" transform="rotate({-angle} 150 65)">{i}</text>
                </g>
                """
            else:
                html += f'<line x1="150" y1="30" x2="150" y2="50" stroke="#fff" stroke-width="8" transform="rotate({angle} 150 150)" />'
                
        html += """
        <g id="hour-hand" filter="url(#drop-shadow)">
            <polygon points="140,160 150,70 160,160" fill="#fff" stroke="#000" stroke-width="2" />
        </g>
        <g id="minute-hand" filter="url(#drop-shadow)">
            <polygon points="144,160 150,30 156,160" fill="#fff" stroke="#000" stroke-width="2" />
        </g>
        <g id="second-hand" filter="url(#drop-shadow)">
            <line x1="150" y1="170" x2="150" y2="30" stroke="#ff0000" stroke-width="3" />
            <circle cx="150" cy="150" r="5" fill="#ff0000" />
        </g>
        """

    html += '<circle cx="150" cy="150" r="4" fill="#000" stroke="#fff" stroke-width="2" />'
    html += """
            </svg>
        </div>
        <div id="digital-clock" class="digital-time" style='""" + glow_style + """'>00:00:00</div>
    </div>
    """

    is_local = "true" if timezone == "Local" else "false"
    
    html += f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;500;800;900&family=JetBrains+Mono:wght@700;800&display=swap');
        .clock-wrapper {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }}
        .clock-container {{
            width: 100%;
            max-width: 550px;
            aspect-ratio: 1/1;
            margin: 0 auto;
        }}
        svg {{
            width: 100%;
            height: 100%;
            filter: drop-shadow(0px 30px 40px rgba(0,0,0,0.6));
        }}
        .digital-time {{
            text-align: center;
            font-family: 'JetBrains Mono', monospace;
            font-size: 5rem;
            font-weight: 800;
            margin-top: 30px;
            letter-spacing: 2px;
        }}
    </style>
    
    <script>
    (function() {{
        const isLocal = {is_local};
        const targetTimezone = '{timezone}';
        
        const hourHand = document.getElementById('hour-hand');
        const minuteHand = document.getElementById('minute-hand');
        const secondHand = document.getElementById('second-hand');
        const subSecondHand = document.getElementById('sub-second-hand');
        const dClock = document.getElementById('digital-clock');
        
        function updateClock() {{
            let now = new Date();
            
            if (!isLocal) {{
                const tzString = now.toLocaleString('en-US', {{ timeZone: targetTimezone }});
                now = new Date(tzString);
            }}
            
            const hours = now.getHours() % 12;
            const minutes = now.getMinutes();
            const seconds = now.getSeconds();
            const milliseconds = now.getMilliseconds();
            
            const hDeg = (hours + minutes/60 + seconds/3600) * 30;
            const mDeg = (minutes + seconds/60 + milliseconds/60000) * 6;
            const sDeg = (seconds + milliseconds/1000) * 6;
            
            if (hourHand) hourHand.setAttribute('transform', `rotate(${{hDeg}} 150 150)`);
            if (minuteHand) minuteHand.setAttribute('transform', `rotate(${{mDeg}} 150 150)`);
            if (secondHand) secondHand.setAttribute('transform', `rotate(${{sDeg}} 150 150)`);
            if (subSecondHand) subSecondHand.setAttribute('transform', `rotate(${{sDeg}} 150 220)`);
            
            if (dClock) {{
                const pad = (n) => n.toString().padStart(2, '0');
                dClock.innerText = `${{pad(now.getHours())}}:${{pad(minutes)}}:${{pad(seconds)}}`;
            }}
            
            requestAnimationFrame(updateClock);
        }}
        
        requestAnimationFrame(updateClock);
    }})();
    </script>
    """

    return html
