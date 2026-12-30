"""
Configuration management for Nova Player.
Saves user preferences (subtitles, dimensions, themes, volume, etc.) to ~/.config/nova-player/config.json
"""

import json
import os
from pathlib import Path

DEFAULT_CONFIG = {
    # Subtitle Configuration
    "sub_font": "Inter",
    "sub_font_size": 42,
    "sub_bold": False,
    "sub_italic": False,
    "sub_color": "#FFFFFF",
    "sub_border_color": "#000000",
    "sub_border_size": 2.5,
    "sub_shadow_color": "#80000000",
    "sub_shadow_offset": 1.5,
    "sub_back_color": "#80000000",
    "sub_box_enabled": False,
    "sub_pos": 100,
    "sub_margin_y": 35,
    "sub_delay": 0.0,
    "sub_ass_override": "scale",

    # Video Dimension & Transform Configuration
    "aspect_ratio": "auto",  # 'auto', '16:9', '4:3', '21:9', '1:1', 'custom'
    "custom_aspect": "16:10",
    "fit_mode": "fit",  # 'fit' (keep aspect), 'fill' (panscan 1.0), 'stretch'
    "zoom": 0.0,        # mpv video-zoom (0.0 = 100%)
    "pan_x": 0.0,
    "pan_y": 0.0,
    "rotate": 0,        # 0, 90, 180, 270
    "flip_h": False,
    "flip_v": False,

    # Video Equalizer / Adjustments
    "brightness": 0,
    "contrast": 0,
    "saturation": 0,
    "gamma": 0,
    "hue": 0,

    # Audio & Playback
    "volume": 100,
    "speed": 1.0,
    "audio_delay": 0.0,
    "youtube_quality": "1080",

    # UI Theme & Experience
    "theme_name": "super_modern",  # super_modern, masculine, feminine, beautiful, rusty, glowing, cyber_violet
    "accent_color": "#8b5cf6",
    "auto_hide_delay_ms": 3000,
    "resume_playback": True,
    "recent_files": [],
    "recent_positions": {},  # {filepath: position_seconds}
}

class ConfigManager:
    def __init__(self):
        self.config_dir = Path.home() / ".config" / "nova-player"
        self.config_file = self.config_dir / "config.json"
        self.config = DEFAULT_CONFIG.copy()
        self.load()

    def load(self):
        try:
            if self.config_file.exists():
                with open(self.config_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.config.update(data)
        except Exception as e:
            print(f"Error loading config: {e}")

    def save(self):
        try:
            self.config_dir.mkdir(parents=True, exist_ok=True)
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=2)
        except Exception as e:
            print(f"Error saving config: {e}")

    def get(self, key, default=None):
        return self.config.get(key, default if default is not None else DEFAULT_CONFIG.get(key))

    def set(self, key, value):
        self.config[key] = value
        self.save()

    def update(self, updates_dict):
        self.config.update(updates_dict)
        self.save()

    def add_recent_file(self, filepath):
        recents = self.config.get("recent_files", [])
        if filepath in recents:
            recents.remove(filepath)
        recents.insert(0, filepath)
        self.config["recent_files"] = recents[:20]
        self.save()

    def save_position(self, filepath, pos):
        if not filepath:
            return
        positions = self.config.get("recent_positions", {})
        positions[filepath] = pos
        self.config["recent_positions"] = positions
        self.save()

    def get_position(self, filepath):
        if not filepath:
            return 0.0
        return self.config.get("recent_positions", {}).get(filepath, 0.0)
