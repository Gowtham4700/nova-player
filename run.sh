#!/usr/bin/env bash
# Nova Player Launcher Script

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_PYTHON="$SCRIPT_DIR/.venv/bin/python"

if [ ! -f "$VENV_PYTHON" ]; then
    echo "Virtual environment not found at $VENV_PYTHON."
    exit 1
fi

# Force XCB / XWayland backend so MPV embeds directly into the player window
export QT_QPA_PLATFORM="xcb"
export PYTHONPATH="$SCRIPT_DIR:$PYTHONPATH"

exec "$VENV_PYTHON" -m nova_player.main "$@"
