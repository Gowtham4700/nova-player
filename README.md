# 🎬 Nova Player

> **A Super-Modern, Highly Customizable Universal Media Player**  
> Powered by the `mpv` engine and built with modern `PyQt6` glassmorphic UI.

---

## ✨ Key Highlights

- **Universal Codec Playback**: Powered by `libmpv`, playing **100% of video and audio formats** (MKV, MP4, WebM, AVI, MOV, FLV, WMV, TS, M2TS, VOB, AV1, HEVC/H.265, H.264, VP9, ProRes, AC3, DTS, TrueHD, FLAC, Opus, etc.) with hardware acceleration.
- **YouTube & Network Video Streaming**: Stream direct YouTube URLs (standard, Shorts, playlists) and network streams (`.m3u8`, RTSP, RTMP, HTTP/HTTPS) powered by `yt-dlp`.
- **Integrated In-Window Studio Drawer**: Zero popup clutter — Subtitle Studio, Dimensions Studio, and Color Grading slide seamlessly inside the main window on the right side of the video.
- **Dedicated Settings Section (⚙️ `Ctrl+,`)**:
  - **Themes Gallery**: Choose from 7 personality themes (*Super Modern*, *Stealth Titanium*, *Sakura Rose Gold*, *Emerald Aurora*, *Industrial Rust*, *Hyper Neon Cyber*, *Cyber Violet*).
  - **Subtitle Defaults**: Configure default font family, font size, primary color, and border style.
  - **Playback & Behavior**: Configure auto-resume from last position, controls auto-hide duration, and default aspect ratio.
  - **Keyboard Shortcuts Reference Guide**.
- **Deep Subtitle Studio (`V`)**:
  - Live real-time preview canvas
  - Font family, size (16px – 90px), Bold & Italic
  - Primary text color picker & one-click swatches
  - Outline/Border color and thickness slider
  - Background box toggle & opacity
  - Millisecond sync delay adjustment (`-0.1s` / `+0.1s`)
  - One-click presets (*Modern Crisp*, *Cinema Gold*, *Cyber Neon*, *High Contrast Box*)
  - Load external `.srt`, `.ass`, `.ssa`, `.vtt` files
- **Deep Video Dimensions & Transform Studio (`A`)**:
  - Aspect Ratio Override: Auto, 16:9, 4:3, 21:9, 1:1, or Custom input
  - Fit Modes: Fit Window (Letterbox), Fill Window (Crop black bars), Stretch
  - Zoom (50% – 400%) & Pan X/Y sliders with Center Pan reset
  - 90°, 180°, 270° Rotation & Horizontal/Vertical Flip (Mirror)
- **Color Grading & Audio Equalizer (`E`)**:
  - Sliders for Brightness, Contrast, Saturation, Gamma, and Hue (-100 to +100)
  - Audio track switcher & latency sync offset
- **Prominent & Comfortable Playbar**:
  - 115px tall comfortable layout
  - 56px glowing play/pause button
  - 8px thick gradient timeline scrubber with hover timestamp preview
  - Wide volume slider with up to 200% volume boost

---

## 🎨 20 Themes Gallery

Categorized into **Hard & Bold**, **Pretty & Aesthetic**, and **Soft & Pastel**:

| Category | Theme | Aesthetic / Personality |
| :--- | :--- | :--- |
| **Hard & Bold** | **Super Modern** | Obsidian Black with razor-sharp Electric Indigo & Laser Cyan |
| **Hard & Bold** | **Stealth Titanium** | Matte Carbon Fiber, Brushed Gunmetal & Tactical Amber |
| **Hard & Bold** | **Industrial Rust** | Weathered Heavy Iron, Raw Steel & Molten Blast Copper |
| **Hard & Bold** | **Midnight OLED** | True 100% Pitch Black OLED, Pure White & Razor Crimson |
| **Hard & Bold** | **Tactical Spec-Ops** | Military Olive Drab, Slate Carbon & Radioactive Lime |
| **Hard & Bold** | **Obsidian Blood** | Dark Pitch Obsidian Armor with Glowing Crimson Flame |
| **Hard & Bold** | **Matrix Terminal** | High-Contrast Retro CRT Terminal & Phosphor Electric Green |
| **Hard & Bold** | **Monaco Gold** | Deep Onyx Velvet with Polished 24K Gold & Metallic Champagne |
| **Pretty & Aesthetic** | **Sakura Rose Gold** | Velvet Night Plum with Pastel Sakura & Champagne Rose Gold |
| **Pretty & Aesthetic** | **Emerald Aurora** | Arctic Abyss illuminated by Luminous Emerald Aurora Waves |
| **Pretty & Aesthetic** | **Hyper Cyberpunk** | Neo-Tokyo Night with Fluorescent Hot Pink & Ultra-Cyan Glow |
| **Pretty & Aesthetic** | **Vaporwave 80s** | Dreamy 1984 Sunset Purple, Turquoise & Iridescent Coral |
| **Pretty & Aesthetic** | **Amethyst Royale** | Opulent Royal Amethyst Quartz & Electric Violet Gradients |
| **Pretty & Aesthetic** | **Sunset Horizon** | Golden Hour Twilight Indigo to Warm Burning Tangerine |
| **Pretty & Aesthetic** | **Celestial Nebula** | Deep Space Dust with Nebula Violet, Stellar Cyan & Star White |
| **Soft & Pastel** | **Nordic Frost** | Soothing Scandinavian Aesthetic with Soft Glacier Mist Blue |
| **Soft & Pastel** | **Matcha & Cream** | Gentle Organic Zen Aesthetic with Matcha Green & Warm Cream |
| **Soft & Pastel** | **Pastel Lavender** | Eye-Friendly Powder Lilac with Whisper Cloud Silver Contrast |
| **Soft & Pastel** | **Peach Mochi** | Delicate Peach Coral, Warm Sand Stone & Apricot Cream |
| **Soft & Pastel** | **Minimalist Studio** | Distraction-Free Neutral Slate Gray & Soft Denim Blue |

---

## 🚀 How to Launch

### Option 1: Terminal Launcher
```bash
/home/gowtham/.gemini/antigravity/scratch/nova-player/run.sh [optional_video_path_or_youtube_url]
```

### Option 2: Desktop Menu
Launch **"Nova Player"** from your application menu or right-click any video and choose **"Open With -> Nova Player"**.

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
| :--- | :--- |
| `Space` | Play / Pause |
| `Left` / `Right` | Seek -10s / +10s |
| `Shift` + `Left` / `Right` | Fine seek 1 second |
| `Up` / `Down` | Volume +5% / -5% |
| `M` | Toggle Mute |
| `F` or `F11` | Toggle Fullscreen |
| `V` | Toggle In-Window Subtitle Studio |
| `A` | Toggle In-Window Dimensions Studio |
| `E` | Toggle Color Grading & Audio Equalizer |
| `L` | Toggle Playlist Queue |
| `Ctrl + ,` | Open Settings & Themes Gallery |
| `O` | Open Local Video File |
| `U` | Open YouTube / Network Stream Dialog |
| `S` | Take Instant Screenshot |
| `Esc` | Close Side Drawer or Exit Fullscreen |
