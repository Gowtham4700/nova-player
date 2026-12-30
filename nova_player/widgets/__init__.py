"""
UI widgets package for Nova Player.
"""

from .modern_slider import ModernSlider
from .osd_overlay import OSDOverlay
from .video_widget import VideoWidget
from .controls_bar import ControlsBar
from .subtitle_studio import SubtitleStudioDialog
from .dimension_studio import DimensionStudioDialog
from .effects_studio import EffectsStudioDialog
from .playlist_drawer import PlaylistDrawer
from .open_url_dialog import OpenUrlDialog
from .integrated_studio import IntegratedStudioDrawer
from .settings_dialog import SettingsDialog

__all__ = [
    "ModernSlider",
    "OSDOverlay",
    "VideoWidget",
    "ControlsBar",
    "SubtitleStudioDialog",
    "DimensionStudioDialog",
    "EffectsStudioDialog",
    "PlaylistDrawer",
    "OpenUrlDialog",
    "IntegratedStudioDrawer",
    "SettingsDialog",
]
