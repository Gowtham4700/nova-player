"""
Core MPV Media Player Engine for Nova Player.
Wraps libmpv via python-mpv with Qt Signals for responsive GUI updates.
Provides universal playback for all modern and legacy video & audio formats.
"""

import locale
import os
import sys
from pathlib import Path
from PyQt6.QtCore import QObject, pyqtSignal, QTimer

# mpv requires LC_NUMERIC to be 'C' for decimal formatting
locale.setlocale(locale.LC_NUMERIC, 'C')
import mpv

QUALITY_FORMATS = {
    "auto": (
        "Auto (Best Available)",
        "bestvideo[protocol^=m3u8]+bestaudio[protocol^=m3u8]/bestvideo+bestaudio/best",
        "Auto"
    ),
    "2160": (
        "4K (2160p Ultra HD)",
        "bestvideo[height<=?2160][protocol^=m3u8]+bestaudio[protocol^=m3u8]/bestvideo[height<=?2160]+bestaudio/best[height<=?2160]/best",
        "4K"
    ),
    "1440": (
        "2K (1440p Quad HD)",
        "bestvideo[height<=?1440][protocol^=m3u8]+bestaudio[protocol^=m3u8]/bestvideo[height<=?1440]+bestaudio/best[height<=?1440]/best",
        "2K"
    ),
    "1080": (
        "1080p (Full HD)",
        "bestvideo[height<=?1080][protocol^=m3u8]+bestaudio[protocol^=m3u8]/bestvideo[height<=?1080]+bestaudio/best[height<=?1080]/best",
        "1080p"
    ),
    "720": (
        "720p (HD)",
        "bestvideo[height<=?720][protocol^=m3u8]+bestaudio[protocol^=m3u8]/bestvideo[height<=?720]+bestaudio/best[height<=?720]/best",
        "720p"
    ),
    "480": (
        "480p (Standard)",
        "bestvideo[height<=?480][protocol^=m3u8]+bestaudio[protocol^=m3u8]/bestvideo[height<=?480]+bestaudio/best[height<=?480]/best",
        "480p"
    ),
    "360": (
        "360p (Medium)",
        "bestvideo[height<=?360][protocol^=m3u8]+bestaudio[protocol^=m3u8]/bestvideo[height<=?360]+bestaudio/best[height<=?360]/best",
        "360p"
    ),
    "240": (
        "240p (Low)",
        "bestvideo[height<=?240][protocol^=m3u8]+bestaudio[protocol^=m3u8]/bestvideo[height<=?240]+bestaudio/best[height<=?240]/best",
        "240p"
    ),
    "144": (
        "144p (Data Saver)",
        "bestvideo[height<=?144][protocol^=m3u8]+bestaudio[protocol^=m3u8]/bestvideo[height<=?144]+bestaudio/best[height<=?144]/best",
        "144p"
    ),
}


class PlayerEngine(QObject):
    # Qt Signals for UI updates
    time_changed = pyqtSignal(float)
    duration_changed = pyqtSignal(float)
    state_changed = pyqtSignal(bool, bool)  # is_playing, is_paused
    file_loaded = pyqtSignal(str, float)    # title, duration
    file_ended = pyqtSignal()
    track_list_changed = pyqtSignal()
    volume_changed = pyqtSignal(float)
    speed_changed = pyqtSignal(float)
    quality_changed = pyqtSignal(str)       # quality_key, e.g. "1080"
    osd_requested = pyqtSignal(str)

    def __init__(self, config_manager, wid=None):
        super().__init__()
        # Ensure LC_NUMERIC is 'C' right before mpv initialization
        locale.setlocale(locale.LC_NUMERIC, 'C')
        self.config = config_manager
        self.wid = wid
        self.current_file = None
        self.is_loaded = False
        self._flip_h = False
        self._flip_v = False
        self._loop_a = None
        self._loop_b = None
        self.current_quality = self.config.get("youtube_quality", "1080")
        if self.current_quality not in QUALITY_FORMATS:
            self.current_quality = "1080"
        init_ytdl_format = QUALITY_FORMATS[self.current_quality][1]

        # Initialize MPV instance
        mpv_kwargs = {
            "input_default_bindings": False,
            "input_vo_keyboard": False,
            "osc": False,  # We use our own modern UI
            "ytdl": True,  # Enables YouTube and network stream playback
            "script_opts": "ytdl_hook-ytdl_path=/usr/bin/yt-dlp",
            "ytdl_format": init_ytdl_format,
            "audio_pitch_correction": "yes",
            "volume_max": 200,
            "cursor_autohide": "no",
            # Network streaming & buffer stabilization
            "demuxer_max_bytes": 150 * 1024 * 1024,
            "demuxer_max_back_bytes": 50 * 1024 * 1024,
            "demuxer_readahead_secs": 30,
            "force_seekable": "yes",
            "hr_seek": "yes",
            "hr_seek_framedrop": "yes",
            "network_timeout": 15,
            "cache": "yes",
            "cache_secs": 30,
            "cache_pause": "yes",
            "cache_pause_wait": 2,
        }

        if wid is not None:
            mpv_kwargs["wid"] = str(wid)
            mpv_kwargs["vo"] = "gpu,x11"
            mpv_kwargs["gpu_context"] = "x11egl"
            mpv_kwargs["x11_bypass_compositor"] = "no"

        self.mpv = mpv.MPV(**mpv_kwargs)

        # Apply saved user preferences
        self._apply_initial_config()

        # Set up property observers
        self._setup_observers()

    def _apply_initial_config(self):
        """Load and apply saved preferences from config."""
        c = self.config
        try:
            self.mpv.volume = float(c.get("volume", 100))
            self.mpv.speed = float(c.get("speed", 1.0))
            self.mpv.audio_delay = float(c.get("audio_delay", 0.0))

            # Subtitle styling
            self.set_subtitle_style(
                font=c.get("sub_font", "Inter"),
                size=c.get("sub_font_size", 42),
                color=c.get("sub_color", "#FFFFFF"),
                border_color=c.get("sub_border_color", "#000000"),
                border_size=c.get("sub_border_size", 2.5),
                shadow_color=c.get("sub_shadow_color", "#80000000"),
                shadow_offset=c.get("sub_shadow_offset", 1.5),
                back_color=c.get("sub_back_color", "#80000000"),
                box_enabled=c.get("sub_box_enabled", False),
                pos=c.get("sub_pos", 100),
                margin_y=c.get("sub_margin_y", 35),
                bold=c.get("sub_bold", False),
                italic=c.get("sub_italic", False),
                delay=c.get("sub_delay", 0.0),
            )

            # Video dimensions & transforms
            self.set_aspect_ratio(c.get("aspect_ratio", "auto"), c.get("custom_aspect", "16:9"))
            self.set_fit_mode(c.get("fit_mode", "fit"))
            self.set_zoom(c.get("zoom", 0.0))
            self.set_pan(c.get("pan_x", 0.0), c.get("pan_y", 0.0))
            self.set_rotation(c.get("rotate", 0))

            # Video equalizer
            self.set_equalizer(
                brightness=c.get("brightness", 0),
                contrast=c.get("contrast", 0),
                saturation=c.get("saturation", 0),
                gamma=c.get("gamma", 0),
                hue=c.get("hue", 0),
            )
        except Exception as e:
            print(f"Error applying initial config: {e}")

    def _setup_observers(self):
        """Set up mpv property observers to update UI."""
        @self.mpv.property_observer("time-pos")
        def on_time(name, value):
            if value is not None:
                self.time_changed.emit(float(value))

        @self.mpv.property_observer("duration")
        def on_duration(name, value):
            if value is not None:
                self.duration_changed.emit(float(value))

        @self.mpv.property_observer("pause")
        def on_pause(name, value):
            is_paused = bool(value)
            is_playing = self.is_loaded and not is_paused
            self.state_changed.emit(is_playing, is_paused)

        @self.mpv.property_observer("track-list")
        def on_tracks(name, value):
            self.track_list_changed.emit()

        @self.mpv.property_observer("volume")
        def on_volume(name, value):
            if value is not None:
                self.volume_changed.emit(float(value))

        @self.mpv.property_observer("speed")
        def on_speed(name, value):
            if value is not None:
                self.speed_changed.emit(float(value))

        @self.mpv.property_observer("eof-reached")
        def on_eof(name, value):
            if value:
                self.file_ended.emit()

        @self.mpv.property_observer("media-title")
        def on_media_title(name, value):
            if value and self.is_loaded:
                try:
                    self.mpv.start = "none"
                except Exception:
                    pass
                dur = float(self.mpv.duration or 0.0)
                self.file_loaded.emit(str(value), dur)

    # Playback Controls
    def play_file(self, file_path, start_time=None):
        """Plays a local file or network stream URL."""
        if not file_path:
            return

        self.current_file = str(file_path)
        is_url = self.current_file.startswith(("http://", "https://", "rtsp://", "rtmp://", "ytdl://"))

        # Check resume position if configured
        if start_time is None and self.config.get("resume_playback", True) and not is_url:
            saved_pos = self.config.get_position(self.current_file)
            if saved_pos > 5.0:  # Only resume if more than 5s in
                start_time = saved_pos

        if start_time and start_time > 0:
            self.mpv.start = f"{start_time}"
        else:
            self.mpv.start = "none"

        self.mpv.command("loadfile", self.current_file)
        self.is_loaded = True
        self.mpv.pause = False

        if not is_url:
            self.config.add_recent_file(self.current_file)
            title = Path(self.current_file).name
        else:
            title = self.current_file

        self.file_loaded.emit(title, 0.0)

    def toggle_play(self):
        if not self.is_loaded:
            return
        self.mpv.pause = not self.mpv.pause

    def pause(self):
        if self.is_loaded:
            self.mpv.pause = True

    def resume(self):
        if self.is_loaded:
            self.mpv.pause = False

    def stop(self):
        if self.is_loaded:
            if self.current_file:
                # Save last position
                try:
                    pos = self.mpv.time_pos or 0.0
                    self.config.save_position(self.current_file, pos)
                except Exception:
                    pass
            self.mpv.command("stop")
            self.is_loaded = False
            self.state_changed.emit(False, False)

    def seek(self, seconds, relative=False):
        if not self.is_loaded:
            return
        try:
            if relative:
                self.mpv.command("seek", seconds, "relative")
            else:
                self.mpv.command("seek", seconds, "absolute")
        except Exception as e:
            print(f"Seek error: {e}")

    def frame_step(self):
        if self.is_loaded:
            self.mpv.command("frame-step")

    def frame_back_step(self):
        if self.is_loaded:
            self.mpv.command("frame-back-step")

    # Volume & Speed
    def set_volume(self, val):
        val = max(0.0, min(200.0, float(val)))
        self.mpv.volume = val
        self.config.set("volume", val)

    def set_speed(self, val):
        val = max(0.1, min(10.0, float(val)))
        self.mpv.speed = val
        self.config.set("speed", val)

    # Subtitle Customization
    def get_subtitle_tracks(self):
        """Returns list of subtitle tracks with {id, title, lang, selected}."""
        tracks = []
        try:
            raw_tracks = self.mpv.track_list or []
            for t in raw_tracks:
                if t.get("type") == "sub":
                    tracks.append({
                        "id": t.get("id"),
                        "title": t.get("title") or t.get("lang") or f"Sub Track {t.get('id')}",
                        "lang": t.get("lang", "unknown"),
                        "selected": t.get("selected", False),
                        "codec": t.get("codec", ""),
                    })
        except Exception as e:
            print(f"Error getting sub tracks: {e}")
        return tracks

    def select_subtitle_track(self, track_id):
        """Select a subtitle track by ID, or 'no' / False to disable."""
        try:
            self.mpv.sid = track_id if track_id != "no" else "no"
        except Exception as e:
            print(f"Error selecting sub track: {e}")

    def add_external_subtitle(self, subtitle_path):
        """Loads an external subtitle file (.srt, .ass, .ssa, .vtt)."""
        if not os.path.exists(subtitle_path):
            return False
        try:
            self.mpv.command("sub-add", str(subtitle_path), "select")
            self.osd_requested.emit(f"Loaded subtitle: {Path(subtitle_path).name}")
            return True
        except Exception as e:
            print(f"Error adding external subtitle: {e}")
            return False

    def set_subtitle_style(
        self,
        font=None,
        size=None,
        color=None,
        border_color=None,
        border_size=None,
        shadow_color=None,
        shadow_offset=None,
        back_color=None,
        box_enabled=None,
        pos=None,
        margin_y=None,
        bold=None,
        italic=None,
        delay=None,
    ):
        """Customizes every aspect of subtitle rendering in real-time."""
        try:
            if font is not None:
                self.mpv.sub_font = str(font)
                self.config.set("sub_font", str(font))

            if size is not None:
                self.mpv.sub_font_size = float(size)
                self.config.set("sub_font_size", float(size))

            if color is not None:
                # Convert #RRGGBB to mpv format
                self.mpv.sub_color = color
                self.config.set("sub_color", color)

            if border_color is not None:
                self.mpv.sub_border_color = border_color
                self.config.set("sub_border_color", border_color)

            if border_size is not None:
                self.mpv.sub_border_size = float(border_size)
                self.config.set("sub_border_size", float(border_size))

            if shadow_color is not None:
                self.mpv.sub_shadow_color = shadow_color
                self.config.set("sub_shadow_color", shadow_color)

            if shadow_offset is not None:
                self.mpv.sub_shadow_offset = float(shadow_offset)
                self.config.set("sub_shadow_offset", float(shadow_offset))

            if back_color is not None:
                self.mpv.sub_back_color = back_color
                self.config.set("sub_back_color", back_color)

            if box_enabled is not None:
                # mpv sub-box or sub-back-color transparency
                self.config.set("sub_box_enabled", bool(box_enabled))
                if not box_enabled:
                    self.mpv.sub_back_color = "#00000000"  # transparent
                elif back_color:
                    self.mpv.sub_back_color = back_color
                else:
                    self.mpv.sub_back_color = "#80000000"

            if pos is not None:
                self.mpv.sub_pos = float(pos)
                self.config.set("sub_pos", float(pos))

            if margin_y is not None:
                self.mpv.sub_margin_y = int(margin_y)
                self.config.set("sub_margin_y", int(margin_y))

            if bold is not None:
                self.mpv.sub_bold = bool(bold)
                self.config.set("sub_bold", bool(bold))

            if italic is not None:
                self.mpv.sub_italic = bool(italic)
                self.config.set("sub_italic", bool(italic))

            if delay is not None:
                self.mpv.sub_delay = float(delay)
                self.config.set("sub_delay", float(delay))

            # Force subtitle styling over styled ASS subtitles if enabled
            self.mpv.sub_ass_override = "force"
        except Exception as e:
            print(f"Error setting subtitle style: {e}")

    def adjust_subtitle_delay(self, delta):
        """Adjusts subtitle delay in seconds (e.g. +0.1 or -0.1)."""
        try:
            curr = float(self.mpv.sub_delay or 0.0)
            new_delay = round(curr + delta, 3)
            self.mpv.sub_delay = new_delay
            self.config.set("sub_delay", new_delay)
            self.osd_requested.emit(f"Subtitle Sync: {new_delay:+.2f}s")
            return new_delay
        except Exception as e:
            print(f"Error adjusting sub delay: {e}")
            return 0.0

    # Video Dimensions & Transformations
    def set_aspect_ratio(self, mode="auto", custom_value="16:9"):
        """
        Sets aspect ratio: 'auto' (-2.0), '16:9', '4:3', '21:9', '1:1', or 'custom'.
        """
        try:
            if mode == "auto":
                self.mpv.video_aspect_override = "-2.0"
            elif mode == "16:9":
                self.mpv.video_aspect_override = "16:9"
            elif mode == "4:3":
                self.mpv.video_aspect_override = "4:3"
            elif mode == "21:9":
                self.mpv.video_aspect_override = "21:9"
            elif mode == "1:1":
                self.mpv.video_aspect_override = "1:1"
            elif mode == "custom":
                self.mpv.video_aspect_override = custom_value
            self.config.set("aspect_ratio", mode)
            if mode == "custom":
                self.config.set("custom_aspect", custom_value)
            self.osd_requested.emit(f"Aspect Ratio: {mode.upper() if mode != 'custom' else custom_value}")
        except Exception as e:
            print(f"Error setting aspect ratio: {e}")

    def set_fit_mode(self, mode="fit"):
        """
        Sets display fit mode:
        'fit': Letterboxed (keep aspect)
        'fill': Crop to fill window (panscan 1.0)
        'stretch': Ignore aspect ratio and stretch to window
        """
        try:
            if mode == "fit":
                self.mpv.panscan = 0.0
                self.mpv.keepaspect = True
            elif mode == "fill":
                self.mpv.panscan = 1.0
                self.mpv.keepaspect = True
            elif mode == "stretch":
                self.mpv.panscan = 0.0
                self.mpv.keepaspect = False
            self.config.set("fit_mode", mode)
            self.osd_requested.emit(f"Scaling Mode: {mode.title()}")
        except Exception as e:
            print(f"Error setting fit mode: {e}")

    def set_zoom(self, zoom_val):
        """Sets zoom factor (0.0 = normal 100%, 0.5 = 150%, etc.)."""
        try:
            val = float(zoom_val)
            self.mpv.video_zoom = val
            self.config.set("zoom", val)
            scale_percent = int((2 ** val) * 100)
            self.osd_requested.emit(f"Zoom: {scale_percent}%")
        except Exception as e:
            print(f"Error setting zoom: {e}")

    def set_pan(self, pan_x, pan_y):
        """Pan zoomed video horizontally and vertically (-1.0 to 1.0)."""
        try:
            self.mpv.video_pan_x = float(pan_x)
            self.mpv.video_pan_y = float(pan_y)
            self.config.set("pan_x", float(pan_x))
            self.config.set("pan_y", float(pan_y))
        except Exception as e:
            print(f"Error setting pan: {e}")

    def set_rotation(self, degrees):
        """Rotate video by 0, 90, 180, or 270 degrees."""
        try:
            deg = int(degrees) % 360
            self.mpv.video_rotate = deg
            self.config.set("rotate", deg)
            self.osd_requested.emit(f"Rotation: {deg}°")
        except Exception as e:
            print(f"Error setting rotation: {e}")

    def set_flips(self, flip_h, flip_v):
        """Mirror video horizontally or vertically."""
        self._flip_h = bool(flip_h)
        self._flip_v = bool(flip_v)
        self.config.set("flip_h", self._flip_h)
        self.config.set("flip_v", self._flip_v)

        try:
            filters = []
            if self._flip_h:
                filters.append("hflip")
            if self._flip_v:
                filters.append("vflip")

            if filters:
                self.mpv.command("vf", "set", ",".join(filters))
            else:
                self.mpv.command("vf", "clr", "")
        except Exception as e:
            print(f"Error applying flip filters: {e}")

    # Video Equalizer & Color Grading
    def set_equalizer(self, brightness=0, contrast=0, saturation=0, gamma=0, hue=0):
        try:
            self.mpv.brightness = int(brightness)
            self.mpv.contrast = int(contrast)
            self.mpv.saturation = int(saturation)
            self.mpv.gamma = int(gamma)
            self.mpv.hue = int(hue)

            self.config.update({
                "brightness": int(brightness),
                "contrast": int(contrast),
                "saturation": int(saturation),
                "gamma": int(gamma),
                "hue": int(hue),
            })
        except Exception as e:
            print(f"Error setting equalizer: {e}")

    # Audio Customization & Delay
    def get_audio_tracks(self):
        tracks = []
        try:
            raw_tracks = self.mpv.track_list or []
            for t in raw_tracks:
                if t.get("type") == "audio":
                    tracks.append({
                        "id": t.get("id"),
                        "title": t.get("title") or t.get("lang") or f"Audio Track {t.get('id')}",
                        "lang": t.get("lang", "unknown"),
                        "selected": t.get("selected", False),
                        "channels": t.get("audio-channels", 2),
                    })
        except Exception as e:
            print(f"Error getting audio tracks: {e}")
        return tracks

    def select_audio_track(self, track_id):
        try:
            self.mpv.aid = track_id
        except Exception as e:
            print(f"Error selecting audio track: {e}")

    def adjust_audio_delay(self, delta):
        try:
            curr = float(self.mpv.audio_delay or 0.0)
            new_delay = round(curr + delta, 3)
            self.mpv.audio_delay = new_delay
            self.config.set("audio_delay", new_delay)
            self.osd_requested.emit(f"Audio Sync: {new_delay:+.2f}s")
            return new_delay
        except Exception as e:
            print(f"Error adjusting audio delay: {e}")
            return 0.0

    # Video Clarity / Quality for YouTube & Streams
    def get_quality(self):
        return self.current_quality

    def get_quality_short_label(self):
        return QUALITY_FORMATS.get(self.current_quality, ("", "", "1080p"))[2]

    def get_quality_label(self):
        return QUALITY_FORMATS.get(self.current_quality, ("1080p (Full HD)", "", "1080p"))[0]

    def set_quality(self, quality_key):
        if quality_key not in QUALITY_FORMATS:
            return

        if quality_key == self.current_quality and self.is_loaded:
            self.osd_requested.emit(f"Clarity is already {self.get_quality_short_label()}")
            return

        if getattr(self, "_is_switching_quality", False):
            self.osd_requested.emit("Switching clarity in progress...")
            return

        self._is_switching_quality = True
        self.current_quality = quality_key
        self.config.set("youtube_quality", quality_key)

        label, fmt, short_lbl = QUALITY_FORMATS[quality_key]
        try:
            self.mpv.ytdl_format = fmt
        except Exception as e:
            print(f"Error setting ytdl_format: {e}")

        self.quality_changed.emit(quality_key)

        # If currently playing an online stream or YouTube URL, seamlessly reload at current timestamp
        is_stream = bool(self.current_file and self.current_file.startswith(("http://", "https://", "rtsp://", "rtmp://", "ytdl://")))
        if is_stream and (self.is_loaded or getattr(self.mpv, "idle_active", True) is False):
            pos = float(self.mpv.time_pos or 0.0)
            was_paused = bool(self.mpv.pause) if self.mpv.pause is not None else False
            self.mpv.start = f"{pos}"
            self.mpv.command("loadfile", self.current_file)
            if was_paused:
                self.mpv.pause = True
            else:
                self.mpv.pause = False
            self.osd_requested.emit(f"Clarity: {label}")
        else:
            self.osd_requested.emit(f"Stream Clarity: {label}")

        from PyQt6.QtCore import QTimer
        QTimer.singleShot(2500, lambda: setattr(self, "_is_switching_quality", False))

    # Screenshot & Utilities
    def take_screenshot(self, output_dir=None, with_subtitles=True):
        """Captures a screenshot of the current video frame."""
        if not self.is_loaded:
            return None
        try:
            if not output_dir:
                output_dir = Path.home() / "Pictures" / "NovaPlayer"
            output_dir = Path(output_dir)
            output_dir.mkdir(parents=True, exist_ok=True)

            import time
            filename = f"Nova_Screenshot_{int(time.time())}.png"
            filepath = output_dir / filename

            sub_mode = "subtitles" if with_subtitles else "video"
            self.mpv.command("screenshot-to-file", str(filepath), sub_mode)
            self.osd_requested.emit(f"Screenshot saved: {filename}")
            return str(filepath)
        except Exception as e:
            print(f"Error taking screenshot: {e}")
            return None

    def toggle_ab_loop(self):
        """Sets A-B repeat loop points."""
        try:
            curr_pos = self.mpv.time_pos or 0.0
            if self._loop_a is None:
                self._loop_a = curr_pos
                self.mpv.ab_loop_a = curr_pos
                self.osd_requested.emit(f"Loop Point A: {self._format_time(curr_pos)}")
            elif self._loop_b is None:
                self._loop_b = curr_pos
                self.mpv.ab_loop_b = curr_pos
                self.osd_requested.emit(f"Looping A-B: {self._format_time(self._loop_a)} ⇄ {self._format_time(curr_pos)}")
            else:
                self._loop_a = None
                self._loop_b = None
                self.mpv.ab_loop_a = "no"
                self.mpv.ab_loop_b = "no"
                self.osd_requested.emit("A-B Loop Cleared")
        except Exception as e:
            print(f"Error toggling AB loop: {e}")

    @staticmethod
    def _format_time(seconds):
        seconds = int(seconds or 0)
        h = seconds // 3600
        m = (seconds % 3600) // 60
        s = seconds % 60
        if h > 0:
            return f"{h:02d}:{m:02d}:{s:02d}"
        return f"{m:02d}:{s:02d}"

    def terminate(self):
        try:
            self.stop()
            self.mpv.command("quit")
        except Exception:
            pass
        try:
            self.mpv.terminate()
        except Exception:
            pass
