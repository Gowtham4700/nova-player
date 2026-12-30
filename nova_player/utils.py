"""
Utility helpers for Nova Player: native system file picker and dialogs.
Completely immune to Qt theme corruption — always maintains standard system contrast.
"""

import shutil
import subprocess
from pathlib import Path
from PyQt6.QtWidgets import QFileDialog


def pick_file_native(parent=None, title="Open File", file_filter="All Media (*.mp4, *.mkv, *.webm) | *.mp4 *.mkv *.webm *.avi *.mov *.flv *.wmv *.ts *.m2ts *.vob *.iso *.mp3 *.flac *.m4a *.wav", qt_filter="All Media (*.mp4 *.mkv *.webm *.avi *.mov *.flv *.wmv *.ts *.m2ts *.vob *.iso *.mp3 *.flac *.m4a *.wav);;All Files (*.*)"):
    """
    Opens a native desktop file chooser (Zenity on Linux GNOME/Wayland/X11).
    This guarantees 100% native system contrast and is completely unaffected
    by application stylesheet themes.
    Falls back gracefully to QFileDialog if Zenity is not present.
    """
    if shutil.which("zenity"):
        try:
            cmd = [
                "zenity", "--file-selection",
                f"--title={title}",
                f"--file-filter={file_filter}",
                "--file-filter=All Files | *"
            ]
            res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            if res.returncode == 0:
                chosen = res.stdout.strip()
                if chosen and Path(chosen).exists():
                    return chosen
            return None
        except Exception:
            pass

    # Fallback to Qt File Dialog
    file_path, _ = QFileDialog.getOpenFileName(parent, title, "", qt_filter)
    return file_path or None
