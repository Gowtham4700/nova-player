"""
Rich Theme Engine for Nova Player.
Comprehensive suite of 20 professionally crafted themes categorized into:
- Hard & Bold (Stealth Titanium, Industrial Rust, Midnight OLED, Tactical Spec-Ops, Obsidian Blood, Matrix Terminal, Monaco Gold, Super Modern)
- Pretty & Aesthetic (Sakura Rose Gold, Emerald Aurora, Hyper Cyberpunk, Vaporwave 80s, Amethyst Royale, Sunset Horizon, Celestial Nebula)
- Soft & Pastel (Nordic Frost, Matcha & Cream, Pastel Lavender, Peach Mochi, Minimalist Slate)
"""

THEMES = {
    # =========================================================================
    # HARD & BOLD THEMES
    # =========================================================================
    "super_modern": {
        "name": "Super Modern",
        "category": "Hard & Bold",
        "description": "Obsidian Black canvas with razor-sharp Electric Indigo & Laser Cyan neon accents",
        "accent": "#6366f1",
        "accent_hover": "#818cf8",
        "accent_active": "#4f46e5",
        "accent_glow": "rgba(99, 102, 241, 0.4)",
        "bg_dark": "#07090e",
        "bg_surface": "#0f131d",
        "bg_card": "#161b29",
        "bg_input": "#0b0e16",
        "border": "#283046",
        "text_primary": "#f8fafc",
        "text_secondary": "#cbd5e1",
        "text_muted": "#94a3b8",
        "preview_colors": ["#07090e", "#161b29", "#6366f1", "#06b6d4"],
    },
    "stealth_titanium": {
        "name": "Stealth Titanium",
        "category": "Hard & Bold",
        "description": "Tactical matte carbon fiber, brushed gunmetal & high-visibility amber hazard",
        "accent": "#f59e0b",
        "accent_hover": "#fbbf24",
        "accent_active": "#d97706",
        "accent_glow": "rgba(245, 158, 11, 0.35)",
        "bg_dark": "#0c0e12",
        "bg_surface": "#141820",
        "bg_card": "#1c222e",
        "bg_input": "#0e1117",
        "border": "#2e384d",
        "text_primary": "#f8fafc",
        "text_secondary": "#cbd5e1",
        "text_muted": "#94a3b8",
        "preview_colors": ["#0c0e12", "#1c222e", "#f59e0b", "#718096"],
    },
    "industrial_rust": {
        "name": "Industrial Rust",
        "category": "Hard & Bold",
        "description": "Weathered heavy iron plating, raw industrial steel & molten blast copper",
        "accent": "#ea580c",
        "accent_hover": "#f97316",
        "accent_active": "#c2410c",
        "accent_glow": "rgba(234, 88, 12, 0.35)",
        "bg_dark": "#100a07",
        "bg_surface": "#19110c",
        "bg_card": "#261a13",
        "bg_input": "#120c08",
        "border": "#422c21",
        "text_primary": "#ffedd5",
        "text_secondary": "#fed7aa",
        "text_muted": "#fdba74",
        "preview_colors": ["#100a07", "#261a13", "#ea580c", "#f97316"],
    },
    "midnight_oled": {
        "name": "Midnight OLED",
        "category": "Hard & Bold",
        "description": "True 100% pitch black OLED canvas, razor-sharp silver & vivid crimson edge",
        "accent": "#e11d48",
        "accent_hover": "#f43f5e",
        "accent_active": "#be123c",
        "accent_glow": "rgba(225, 29, 72, 0.4)",
        "bg_dark": "#000000",
        "bg_surface": "#0a0a0a",
        "bg_card": "#141414",
        "bg_input": "#050505",
        "border": "#262626",
        "text_primary": "#ffffff",
        "text_secondary": "#e5e5e5",
        "text_muted": "#a3a3a3",
        "preview_colors": ["#000000", "#141414", "#e11d48", "#ffffff"],
    },
    "tactical_specops": {
        "name": "Tactical Spec-Ops",
        "category": "Hard & Bold",
        "description": "Military night-vision palette with matte olive drab, slate carbon & radar lime",
        "accent": "#84cc16",
        "accent_hover": "#a3e635",
        "accent_active": "#65a30d",
        "accent_glow": "rgba(132, 204, 22, 0.35)",
        "bg_dark": "#0b0f0b",
        "bg_surface": "#131a13",
        "bg_card": "#1b261b",
        "bg_input": "#0e140e",
        "border": "#2d3f2d",
        "text_primary": "#f7fee7",
        "text_secondary": "#d9f99d",
        "text_muted": "#bef264",
        "preview_colors": ["#0b0f0b", "#1b261b", "#84cc16", "#4d7c0f"],
    },
    "blood_obsidian": {
        "name": "Obsidian Blood",
        "category": "Hard & Bold",
        "description": "Aggressive dark pitch obsidian armor with intense crimson red flame glow",
        "accent": "#dc2626",
        "accent_hover": "#ef4444",
        "accent_active": "#b91c1c",
        "accent_glow": "rgba(220, 38, 38, 0.45)",
        "bg_dark": "#0a0404",
        "bg_surface": "#160a0a",
        "bg_card": "#241010",
        "bg_input": "#100606",
        "border": "#451a1a",
        "text_primary": "#fef2f2",
        "text_secondary": "#fecaca",
        "text_muted": "#f87171",
        "preview_colors": ["#0a0404", "#241010", "#dc2626", "#991b1b"],
    },
    "matrix_terminal": {
        "name": "Matrix Terminal",
        "category": "Hard & Bold",
        "description": "High-contrast CRT cyber deck with phosphor electric green and deep terminal black",
        "accent": "#22c55e",
        "accent_hover": "#4ade80",
        "accent_active": "#16a34a",
        "accent_glow": "rgba(34, 197, 94, 0.4)",
        "bg_dark": "#020a04",
        "bg_surface": "#07160b",
        "bg_card": "#0c2412",
        "bg_input": "#040e06",
        "border": "#15421f",
        "text_primary": "#f0fdf4",
        "text_secondary": "#bbf7d0",
        "text_muted": "#86efac",
        "preview_colors": ["#020a04", "#0c2412", "#22c55e", "#15803d"],
    },
    "monaco_gold": {
        "name": "Monaco Gold",
        "category": "Hard & Bold",
        "description": "Ultra-luxurious deep onyx velvet with polished 24K gold & champagne accents",
        "accent": "#eab308",
        "accent_hover": "#facc15",
        "accent_active": "#ca8a04",
        "accent_glow": "rgba(234, 179, 8, 0.35)",
        "bg_dark": "#0c0a06",
        "bg_surface": "#17140c",
        "bg_card": "#241f13",
        "bg_input": "#100d08",
        "border": "#3d3420",
        "text_primary": "#fefce8",
        "text_secondary": "#fef08a",
        "text_muted": "#fde047",
        "preview_colors": ["#0c0a06", "#241f13", "#eab308", "#ca8a04"],
    },

    # =========================================================================
    # PRETTY & AESTHETIC THEMES
    # =========================================================================
    "sakura_rose": {
        "name": "Sakura Rose Gold",
        "category": "Pretty & Aesthetic",
        "description": "Velvet night plum with soft pastel sakura petals, champagne rose gold & soft glow",
        "accent": "#f43f5e",
        "accent_hover": "#fb7185",
        "accent_active": "#e11d48",
        "accent_glow": "rgba(244, 63, 94, 0.35)",
        "bg_dark": "#120714",
        "bg_surface": "#1d0d21",
        "bg_card": "#2a1430",
        "bg_input": "#160a19",
        "border": "#462150",
        "text_primary": "#fff1f2",
        "text_secondary": "#fecdd3",
        "text_muted": "#fda4af",
        "preview_colors": ["#120714", "#2a1430", "#f43f5e", "#fda4af"],
    },
    "emerald_aurora": {
        "name": "Emerald Aurora",
        "category": "Pretty & Aesthetic",
        "description": "Arctic midnight abyss illuminated by breathtaking emerald aurora borealis waves",
        "accent": "#10b981",
        "accent_hover": "#34d399",
        "accent_active": "#059669",
        "accent_glow": "rgba(16, 185, 129, 0.35)",
        "bg_dark": "#040f12",
        "bg_surface": "#0a191e",
        "bg_card": "#10262e",
        "bg_input": "#071318",
        "border": "#1c3f4c",
        "text_primary": "#ecfdf5",
        "text_secondary": "#a7f3d0",
        "text_muted": "#6ee7b7",
        "preview_colors": ["#040f12", "#10262e", "#10b981", "#06b6d4"],
    },
    "hyper_cyberpunk": {
        "name": "Hyper Cyberpunk",
        "category": "Pretty & Aesthetic",
        "description": "High-voltage neo-Tokyo night with shocking hot pink & ultra-cyan fluorescent glow",
        "accent": "#06b6d4",
        "accent_hover": "#22d3ee",
        "accent_active": "#0891b2",
        "accent_glow": "rgba(6, 182, 212, 0.45)",
        "bg_dark": "#060913",
        "bg_surface": "#0e1324",
        "bg_card": "#171e38",
        "bg_input": "#0a0e1c",
        "border": "#28345e",
        "text_primary": "#ecfeff",
        "text_secondary": "#a5f3fc",
        "text_muted": "#67e8f9",
        "preview_colors": ["#060913", "#171e38", "#06b6d4", "#ec4899"],
    },
    "vaporwave_80s": {
        "name": "Vaporwave 80s",
        "category": "Pretty & Aesthetic",
        "description": "Dreamy nostalgic 1984 aesthetic with sunset purple, turquoise & neon coral",
        "accent": "#ec4899",
        "accent_hover": "#f472b6",
        "accent_active": "#db2777",
        "accent_glow": "rgba(236, 72, 153, 0.35)",
        "bg_dark": "#120a1c",
        "bg_surface": "#1d112e",
        "bg_card": "#2a1942",
        "bg_input": "#160d24",
        "border": "#46296d",
        "text_primary": "#fdf2f8",
        "text_secondary": "#fbcfe8",
        "text_muted": "#f472b6",
        "preview_colors": ["#120a1c", "#2a1942", "#ec4899", "#06b6d4"],
    },
    "amethyst_royale": {
        "name": "Amethyst Royale",
        "category": "Pretty & Aesthetic",
        "description": "Opulent royal amethyst quartz, electric violet gradients & soft orchid glow",
        "accent": "#8b5cf6",
        "accent_hover": "#a78bfa",
        "accent_active": "#7c3aed",
        "accent_glow": "rgba(139, 92, 246, 0.4)",
        "bg_dark": "#0c0817",
        "bg_surface": "#140e26",
        "bg_card": "#1f163b",
        "bg_input": "#0f0b1e",
        "border": "#352661",
        "text_primary": "#f5f3ff",
        "text_secondary": "#ddd6fe",
        "text_muted": "#c4b5fd",
        "preview_colors": ["#0c0817", "#1f163b", "#8b5cf6", "#c084fc"],
    },
    "sunset_horizon": {
        "name": "Sunset Horizon",
        "category": "Pretty & Aesthetic",
        "description": "Golden hour twilight gradient from dark sapphire into warm burning tangerine",
        "accent": "#f97316",
        "accent_hover": "#fb923c",
        "accent_active": "#ea580c",
        "accent_glow": "rgba(249, 115, 22, 0.35)",
        "bg_dark": "#0a0c16",
        "bg_surface": "#131728",
        "bg_card": "#1e233d",
        "bg_input": "#0e1220",
        "border": "#323a63",
        "text_primary": "#fff7ed",
        "text_secondary": "#ffedd5",
        "text_muted": "#fed7aa",
        "preview_colors": ["#0a0c16", "#1e233d", "#f97316", "#eab308"],
    },
    "celestial_nebula": {
        "name": "Celestial Nebula",
        "category": "Pretty & Aesthetic",
        "description": "Deep cosmos interstellar dust with swirling nebula violet, stellar cyan & star white",
        "accent": "#0ea5e9",
        "accent_hover": "#38bdf8",
        "accent_active": "#0284c7",
        "accent_glow": "rgba(14, 165, 233, 0.35)",
        "bg_dark": "#060914",
        "bg_surface": "#0d142b",
        "bg_card": "#152042",
        "bg_input": "#090e1f",
        "border": "#24356e",
        "text_primary": "#f0f9ff",
        "text_secondary": "#bae6fd",
        "text_muted": "#7dd3fc",
        "preview_colors": ["#060914", "#152042", "#0ea5e9", "#a855f7"],
    },

    # =========================================================================
    # SOFT & PASTEL THEMES
    # =========================================================================
    "nordic_frost": {
        "name": "Nordic Frost",
        "category": "Soft & Pastel",
        "description": "Ultra-clean soothing Scandinavian aesthetic with soft arctic blue & glacier mist",
        "accent": "#38bdf8",
        "accent_hover": "#7dd3fc",
        "accent_active": "#0ea5e9",
        "accent_glow": "rgba(56, 189, 248, 0.3)",
        "bg_dark": "#0c1219",
        "bg_surface": "#131c26",
        "bg_card": "#1b2735",
        "bg_input": "#0e1620",
        "border": "#2b3e54",
        "text_primary": "#f0f9ff",
        "text_secondary": "#e0f2fe",
        "text_muted": "#bae6fd",
        "preview_colors": ["#0c1219", "#1b2735", "#38bdf8", "#e0f2fe"],
    },
    "matcha_cream": {
        "name": "Matcha & Cream",
        "category": "Soft & Pastel",
        "description": "Gentle organic zen aesthetic with soothing matcha green, soft slate & warm cream",
        "accent": "#10b981",
        "accent_hover": "#34d399",
        "accent_active": "#059669",
        "accent_glow": "rgba(16, 185, 129, 0.3)",
        "bg_dark": "#0d1210",
        "bg_surface": "#141c19",
        "bg_card": "#1c2723",
        "bg_input": "#0f1613",
        "border": "#2c3d37",
        "text_primary": "#f2fbf7",
        "text_secondary": "#d1fae5",
        "text_muted": "#a7f3d0",
        "preview_colors": ["#0d1210", "#1c2723", "#10b981", "#fef3c7"],
    },
    "pastel_lavender": {
        "name": "Pastel Lavender",
        "category": "Soft & Pastel",
        "description": "Gentle eye-friendly pastel lilac with soft purple clouds & silky silver contrast",
        "accent": "#a855f7",
        "accent_hover": "#c084fc",
        "accent_active": "#9333ea",
        "accent_glow": "rgba(168, 85, 247, 0.3)",
        "bg_dark": "#100d17",
        "bg_surface": "#181422",
        "bg_card": "#221c30",
        "bg_input": "#130f1c",
        "border": "#362d4c",
        "text_primary": "#faf5ff",
        "text_secondary": "#f3e8ff",
        "text_muted": "#e9d5ff",
        "preview_colors": ["#100d17", "#221c30", "#a855f7", "#e9d5ff"],
    },
    "peach_mochi": {
        "name": "Peach Mochi",
        "category": "Soft & Pastel",
        "description": "Soft warm aesthetic with delicate peach coral, warm sand stone & creamy pastel",
        "accent": "#fb7185",
        "accent_hover": "#fda4af",
        "accent_active": "#f43f5e",
        "accent_glow": "rgba(251, 113, 133, 0.3)",
        "bg_dark": "#150e11",
        "bg_surface": "#20161a",
        "bg_card": "#2d1f25",
        "bg_input": "#191114",
        "border": "#46303a",
        "text_primary": "#fff1f2",
        "text_secondary": "#ffe4e6",
        "text_muted": "#fecdd3",
        "preview_colors": ["#150e11", "#2d1f25", "#fb7185", "#fed7aa"],
    },
    "minimalist_slate": {
        "name": "Minimalist Studio",
        "category": "Soft & Pastel",
        "description": "Distraction-free professional studio with neutral slate gray & soft denim blue",
        "accent": "#64748b",
        "accent_hover": "#94a3b8",
        "accent_active": "#475569",
        "accent_glow": "rgba(100, 116, 139, 0.3)",
        "bg_dark": "#0f172a",
        "bg_surface": "#1e293b",
        "bg_card": "#283548",
        "bg_input": "#131d2e",
        "border": "#3b4d66",
        "text_primary": "#f8fafc",
        "text_secondary": "#e2e8f0",
        "text_muted": "#cbd5e1",
        "preview_colors": ["#0f172a", "#283548", "#64748b", "#94a3b8"],
    },
}

# Backward compatibility aliases for existing saved configs
THEMES["masculine"] = THEMES["stealth_titanium"]
THEMES["rusty"] = THEMES["industrial_rust"]
THEMES["feminine"] = THEMES["sakura_rose"]
THEMES["beautiful"] = THEMES["emerald_aurora"]
THEMES["glowing"] = THEMES["hyper_cyberpunk"]
THEMES["cyber_violet"] = THEMES["amethyst_royale"]


def get_stylesheet(theme_name="super_modern"):
    """
    Generates a complete, rock-solid dark-mode QSS stylesheet with
    bulletproof contrast, zero white-on-white popups, and high readability.
    """
    t = THEMES.get(theme_name)
    if not t:
        t = THEMES.get("super_modern")

    return f"""
    /* Global Application Canvas */
    QMainWindow, QDialog {{
        background-color: {t['bg_dark']};
        color: {t['text_primary']};
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }}

    QWidget {{
        color: {t['text_primary']};
        font-size: 13px;
    }}

    QWidget#centralWidget {{
        background-color: {t['bg_dark']};
    }}

    /* Scroll Areas */
    QScrollArea {{
        border: none;
        background-color: transparent;
    }}

    QScrollArea > QWidget > QWidget {{
        background-color: transparent;
    }}

    /* Side Studio Drawer */
    QFrame#studioDrawer {{
        background-color: {t['bg_surface']};
        border-left: 1px solid {t['border']};
    }}

    /* Control Bars */
    QFrame#controlsFrame {{
        background-color: {t['bg_surface']};
        border-top: 1px solid {t['border']};
    }}

    QFrame#topBarFrame {{
        background-color: {t['bg_surface']};
        border-bottom: 1px solid {t['border']};
    }}

    /* Cards & Group Boxes - Crisp High Contrast */
    QGroupBox {{
        background-color: {t['bg_card']};
        border: 1px solid {t['border']};
        border-radius: 12px;
        margin-top: 24px;
        padding: 18px 14px 14px 14px;
        font-weight: 700;
        font-size: 13px;
        color: {t['accent_hover']};
    }}

    QGroupBox::title {{
        subcontrol-origin: margin;
        subcontrol-position: top left;
        left: 14px;
        padding: 3px 10px;
        background-color: {t['bg_card']};
        border: 1px solid {t['border']};
        border-radius: 6px;
        color: {t['accent_hover']};
        font-weight: 700;
        font-size: 12px;
    }}

    /* Push Buttons */
    QPushButton {{
        background-color: {t['bg_card']};
        color: {t['text_primary']};
        border: 1px solid {t['border']};
        border-radius: 8px;
        padding: 8px 14px;
        font-weight: 600;
        font-size: 13px;
    }}

    QPushButton:hover {{
        background-color: rgba(255, 255, 255, 0.08);
        border: 1px solid {t['accent']};
        color: {t['text_primary']};
    }}

    QPushButton:pressed {{
        background-color: {t['accent_active']};
        color: #ffffff;
    }}

    QPushButton#accentButton {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {t['accent']}, stop:1 {t['accent_hover']});
        color: #ffffff;
        font-weight: 700;
        border: none;
    }}

    QPushButton#accentButton:hover {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {t['accent_hover']}, stop:1 {t['accent']});
    }}

    QPushButton#iconBtn {{
        background-color: transparent;
        border: none;
        border-radius: 20px;
        padding: 6px;
    }}

    QPushButton#iconBtn:hover {{
        background-color: rgba(255, 255, 255, 0.12);
    }}

    /* Prominent Glowing Play/Pause Center Button */
    QPushButton#playBtn {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 {t['accent']}, stop:1 {t['accent_active']});
        border-radius: 28px;
        border: 2px solid rgba(255, 255, 255, 0.25);
    }}

    QPushButton#playBtn:hover {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 {t['accent_hover']}, stop:1 {t['accent']});
        border: 2px solid #ffffff;
    }}

    QPushButton#playBtn:pressed {{
        background-color: {t['accent_active']};
    }}

    /* Track and Toolbar Buttons */
    QPushButton#trackBtn {{
        background-color: rgba(255, 255, 255, 0.08);
        color: {t['text_primary']};
        border: 1px solid {t['border']};
        border-radius: 8px;
        padding: 8px 14px;
        font-weight: 600;
        font-size: 13px;
    }}

    QPushButton#trackBtn:hover {{
        background-color: {t['accent_glow']};
        border: 1px solid {t['accent']};
        color: #ffffff;
    }}

    QPushButton#speedBtn {{
        background-color: rgba(255, 255, 255, 0.08);
        color: {t['text_primary']};
        border: 1px solid {t['border']};
        border-radius: 8px;
        padding: 6px 12px;
        font-weight: 700;
        font-size: 13px;
    }}

    QPushButton#speedBtn:hover {{
        background-color: {t['accent_glow']};
        border: 1px solid {t['accent']};
        color: #ffffff;
    }}

    /* Splash Screen Card */
    QFrame#splashCard {{
        background-color: {t['bg_card']};
        border: 2px solid {t['accent']};
        border-radius: 16px;
    }}

    /* Modern Sliders */
    QSlider::groove:horizontal {{
        height: 6px;
        background: rgba(255, 255, 255, 0.12);
        border-radius: 3px;
    }}

    QSlider::sub-page:horizontal {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {t['accent']}, stop:1 {t['accent_hover']});
        border-radius: 3px;
    }}

    QSlider::handle:horizontal {{
        background: #ffffff;
        border: 2px solid {t['accent']};
        width: 16px;
        height: 16px;
        margin-top: -5px;
        margin-bottom: -5px;
        border-radius: 8px;
    }}

    QSlider::handle:horizontal:hover {{
        background: {t['accent_hover']};
        border: 2px solid #ffffff;
        width: 18px;
        height: 18px;
        margin-top: -6px;
        margin-bottom: -6px;
        border-radius: 9px;
    }}

    /* Controls Bar Timeline Scrubber */
    QSlider#timelineSlider::groove:horizontal {{
        height: 8px;
        background: rgba(255, 255, 255, 0.15);
        border-radius: 4px;
    }}

    QSlider#timelineSlider::sub-page:horizontal {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {t['accent']}, stop:1 {t['accent_hover']});
        border-radius: 4px;
    }}

    QSlider#timelineSlider::handle:horizontal {{
        background: #ffffff;
        border: 3px solid {t['accent']};
        width: 18px;
        height: 18px;
        margin-top: -5px;
        margin-bottom: -5px;
        border-radius: 9px;
    }}

    QSlider#timelineSlider::handle:horizontal:hover {{
        background: {t['accent_hover']};
        border: 3px solid #ffffff;
        width: 20px;
        height: 20px;
        margin-top: -6px;
        margin-bottom: -6px;
        border-radius: 10px;
    }}

    /* Labels */
    QLabel {{
        color: {t['text_primary']};
        font-size: 13px;
    }}

    QLabel#textSecondary {{
        color: {t['text_secondary']};
    }}

    QLabel#sectionHeader {{
        color: {t['accent_hover']};
        font-size: 14px;
        font-weight: 800;
        letter-spacing: 0.5px;
    }}

    /* Text Inputs & Spin Boxes */
    QLineEdit, QSpinBox, QDoubleSpinBox {{
        background-color: {t['bg_input']};
        border: 1px solid {t['border']};
        border-radius: 8px;
        padding: 8px 12px;
        color: {t['text_primary']};
        font-size: 13px;
    }}

    QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
        border: 1px solid {t['accent']};
    }}

    /* Dropdown Combo Boxes — 100% Guaranteed High Contrast (Zero White-on-White) */
    QComboBox {{
        combobox-popup: 0;
        background-color: {t['bg_input']};
        border: 1px solid {t['border']};
        border-radius: 8px;
        padding: 7px 12px;
        color: {t['text_primary']};
        font-size: 13px;
        font-weight: 500;
        min-height: 22px;
    }}

    QComboBox:hover {{
        border: 1px solid {t['accent']};
    }}

    QComboBox:focus, QComboBox:on {{
        border: 1px solid {t['accent_hover']};
    }}

    QComboBox::drop-down {{
        subcontrol-origin: padding;
        subcontrol-position: top right;
        width: 28px;
        border-left: 1px solid {t['border']};
        border-top-right-radius: 8px;
        border-bottom-right-radius: 8px;
        background-color: {t['bg_card']};
    }}

    /* QComboBox Popup List View */
    QComboBox QAbstractItemView,
    QComboBox QListView {{
        background-color: {t['bg_card']};
        border: 1px solid {t['accent']};
        border-radius: 8px;
        color: {t['text_primary']};
        padding: 4px;
        outline: none;
        selection-background-color: {t['accent']};
        selection-color: #ffffff;
    }}

    QComboBox QAbstractItemView::item,
    QComboBox QListView::item {{
        min-height: 30px;
        padding: 6px 12px;
        color: {t['text_primary']};
        background-color: {t['bg_card']};
        border-radius: 4px;
    }}

    QComboBox QAbstractItemView::item:selected,
    QComboBox QAbstractItemView::item:hover,
    QComboBox QListView::item:selected,
    QComboBox QListView::item:hover {{
        background-color: {t['accent']};
        color: #ffffff;
    }}

    /* Context Menus */
    QMenu {{
        background-color: {t['bg_card']};
        border: 1px solid {t['accent']};
        border-radius: 8px;
        padding: 6px;
        color: {t['text_primary']};
        font-size: 13px;
    }}

    QMenu::item {{
        padding: 8px 24px;
        border-radius: 4px;
        color: {t['text_primary']};
    }}

    QMenu::item:selected {{
        background-color: {t['accent']};
        color: #ffffff;
    }}

    QMenu::separator {{
        height: 1px;
        background: {t['border']};
        margin: 4px 8px;
    }}

    /* Checkboxes & Radio Buttons */
    QCheckBox, QRadioButton {{
        color: {t['text_primary']};
        spacing: 8px;
        font-size: 13px;
    }}

    QCheckBox::indicator, QRadioButton::indicator {{
        width: 18px;
        height: 18px;
        border: 1px solid {t['border']};
        background: {t['bg_input']};
        border-radius: 4px;
    }}

    QRadioButton::indicator {{
        border-radius: 9px;
    }}

    QCheckBox::indicator:checked, QRadioButton::indicator:checked {{
        background-color: {t['accent']};
        border: 1px solid {t['accent_hover']};
    }}

    /* Tab Widget & Bars */
    QTabWidget::pane {{
        border: 1px solid {t['border']};
        border-radius: 10px;
        background-color: {t['bg_surface']};
        top: -1px;
    }}

    QTabBar::tab {{
        background: {t['bg_dark']};
        border: 1px solid transparent;
        color: {t['text_secondary']};
        padding: 8px 16px;
        margin-right: 4px;
        border-top-left-radius: 8px;
        border-top-right-radius: 8px;
        font-weight: 600;
        font-size: 13px;
    }}

    QTabBar::tab:selected {{
        background: {t['bg_surface']};
        border: 1px solid {t['border']};
        border-bottom: 1px solid {t['bg_surface']};
        color: {t['accent']};
        font-weight: 700;
    }}

    QTabBar::tab:hover:!selected {{
        background: rgba(255, 255, 255, 0.05);
        color: {t['text_primary']};
    }}

    /* Lists (Playlist Queue) */
    QListWidget {{
        background-color: {t['bg_input']};
        border: 1px solid {t['border']};
        border-radius: 10px;
        padding: 6px;
        color: {t['text_primary']};
    }}

    QListWidget::item {{
        padding: 10px 12px;
        border-radius: 6px;
        margin-bottom: 2px;
    }}

    QListWidget::item:hover {{
        background-color: rgba(255, 255, 255, 0.08);
    }}

    QListWidget::item:selected {{
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {t['accent']}, stop:1 {t['accent_hover']});
        color: #ffffff;
    }}

    /* Scrollbars */
    QScrollBar:vertical {{
        border: none;
        background: transparent;
        width: 8px;
        margin: 0;
    }}

    QScrollBar::handle:vertical {{
        background: rgba(255, 255, 255, 0.2);
        min-height: 24px;
        border-radius: 4px;
    }}

    QScrollBar::handle:vertical:hover {{
        background: {t['accent']};
    }}

    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0;
    }}

    /* Tree and Table Views (File Dialogs, item tables) */
    QTreeView, QTableView, QHeaderView, QHeaderView::section {{
        background-color: {t['bg_card']};
        color: {t['text_primary']};
        border: 1px solid {t['border']};
    }}

    QTreeView::item, QTableView::item {{
        color: {t['text_primary']};
        background-color: {t['bg_card']};
        padding: 4px;
    }}

    QTreeView::item:hover, QTableView::item:hover {{
        background-color: rgba(255, 255, 255, 0.08);
    }}

    QTreeView::item:selected, QTableView::item:selected {{
        background-color: {t['accent']};
        color: #ffffff;
    }}
    """
