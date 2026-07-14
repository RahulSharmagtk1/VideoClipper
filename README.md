# 🎬 Video Clipper Pro

> **Local AI-powered video clipper — free, private, no watermark, no expiry.**
> Turns long videos into viral short clips using Whisper AI + Ollama LLM + FFmpeg.

---

## 📋 Table of Contents

- [Features](#-features)
- [System Requirements](#-system-requirements)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation Guide](#-installation-guide)
- [How to Run](#-how-to-run)
- [How It Works](#-how-it-works)
- [Module Reference](#-module-reference)
- [UI Guide](#-ui-guide)
- [Troubleshooting](#-troubleshooting)
- [Changelog](#-changelog)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📤 **Video Upload** | Upload MP4, MKV, AVI, MOV, WEBM, M4V |
| 🔗 **YouTube Download** | Paste any YouTube URL and auto-download |
| 🎬 **AI Clipping** | Whisper transcribes → Ollama finds best moments |
| ⭐ **Virality Score** | Each clip scored 0–100 for viral potential |
| 📝 **Subtitles** | Burn styled subtitles (font / color / size / position) |
| 🖼️ **Thumbnails** | Auto-generate styled thumbnail per clip |
| 📱 **Platform Optimizer** | YouTube Shorts · Instagram Reels · Normal |
| ⚡ **Speed Control** | 0.5x / 0.75x / 1x / 1.5x / 2x with pitch correction |
| 🎯 **Clip Settings** | Choose number of clips + duration per clip |
| 📊 **Live Progress** | Real-time pipeline with per-step progress bars |
| ⬇️ **Download** | Individual clips + thumbnails + ZIP of everything |
| 🔒 **100% Local** | No API keys, no cloud, no watermarks, no limits |

---

## 💻 System Requirements

### ✅ Tested On (Developer's Machine)

| Component | Spec |
|-----------|------|
| **Laptop** | ASUS TUF Gaming A15 FA506IU |
| **OS** | Windows 11 |
| **CPU** | AMD Ryzen 9 4900H (8-core / 16-thread) |
| **RAM** | 16GB DDR4 |
| **GPU** | NVIDIA GeForce GTX 1660Ti 6GB GDDR6 |
| **Storage** | Samsung 980 PRO 1TB NVMe PCIe 4.0 (7,000 MB/s) |
| **CUDA** | 11.8 |
| **Python** | 3.11 |

### 📊 Minimum Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| OS | Windows 10 / Ubuntu 20.04 / macOS 12 | Windows 11 |
| CPU | 4-core 2.5GHz | 8-core 3.5GHz+ |
| RAM | 8GB | 16GB |
| GPU | None (CPU mode) | NVIDIA GTX 1060+ |
| VRAM | — | 6GB+ |
| Storage | 10GB free | 50GB+ |
| Python | 3.9 | 3.11 |

---

## 🛠️ Tech Stack

| Component | Tool | Version | Purpose |
|-----------|------|---------|---------|
| **Transcription** | OpenAI Whisper | Latest | Speech-to-text with timestamps |
| **AI Analysis** | Ollama + Llama3 | Latest | Find best moments in transcript |
| **Video Processing** | FFmpeg | Latest | Cut, encode, subtitle, speed |
| **Subtitle Format** | ASS / SRT | — | Styled subtitle generation |
| **Thumbnail** | Pillow (PIL) | Latest | Frame extraction + overlay |
| **UI Framework** | Streamlit | Latest | Web-based interface |
| **YouTube DL** | yt-dlp | Latest | Download from YouTube + 1000 sites |
| **GPU Acceleration** | PyTorch + CUDA | 2.7.1+cu118 | Fast Whisper inference |
| **Computer Vision** | OpenCV | 4.13.0 | Video frame handling |

---

## 📁 Project Structure

```
AI VideoClipper/
│
├── 📄 ui.py                    # Main Streamlit UI — run this
├── 📄 clipper.py               # CLI entry point (command-line usage)
├── 📄 transcriber.py           # Whisper transcription module
├── 📄 analyzer.py              # Ollama AI moment finder
├── 📄 cutter.py                # FFmpeg clip cutter + pipeline connector
├── 📄 subtitler.py             # ASS subtitle generator + burner
├── 📄 thumbnailer.py           # Thumbnail frame extractor + designer
├── 📄 platform_optimizer.py    # Platform specs + speed control
├── 📄 downloader.py            # YouTube / URL video downloader
├── 📄 verify.py                # System verification script
├── 📄 requirements.txt         # All Python dependencies
├── 📄 README.md                # This file
│
├── 📁 venv/                    # Python virtual environment
├── 📁 input_videos/            # Put your source videos here
├── 📁 output_clips/            # Generated clips saved here
│   └── 📁 videoname_timestamp/
│       ├── 📁 clips/           # MP4 clip files
│       ├── 📁 thumbnails/      # JPG thumbnail files
│       ├── 📄 transcript.txt   # Full video transcript
│       └── 📄 results.json     # Clip metadata
└── 📁 models/                  # AI model weights (auto-downloaded)
```

---

## 📥 Installation Guide

### Step 1 — Prerequisites

Make sure these are installed on your system:

#### 1A — NVIDIA Driver + CUDA 11.8
```
1. Go to https://www.nvidia.com/drivers
2. Download driver for your GPU (GTX 1660Ti → GeForce 16 Series)
3. Install and restart PC

4. Go to https://developer.nvidia.com/cuda-11-8-0-download-archive
5. Select: Windows → x86_64 → 11 → exe (local)
6. Download (~3GB) → Run installer → Express Install
7. Restart PC
```

Verify CUDA:
```bash
nvcc --version
# Should show: Cuda compilation tools, release 11.8
```

#### 1B — Python 3.11
```
1. Go to https://www.python.org/downloads/release/python-3110/
2. Download "Windows installer (64-bit)"
3. ⚠️ CHECK "Add Python to PATH" before installing
4. Click Install Now
```

Verify:
```bash
python --version
# Should show: Python 3.11.x
```

#### 1C — Git
```
1. Go to https://git-scm.com/download/win
2. Download and install (keep all defaults)
```

#### 1D — FFmpeg
```bash
# Open Command Prompt as Administrator
winget install "FFmpeg (Essentials Build)"
```

Or manual:
```
1. Go to https://ffmpeg.org/download.html → Windows → gyan.dev
2. Download ffmpeg-release-essentials.zip
3. Extract to C:\ffmpeg
4. Add C:\ffmpeg\bin to System PATH
```

Verify:
```bash
ffmpeg -version
# Should show: ffmpeg version 6.x
```

#### 1E — Ollama
```
1. Go to https://ollama.ai
2. Download for Windows → Install
3. Open any terminal and run:

ollama pull llama3
# Downloads ~5GB — wait for completion

ollama list
# Should show: llama3
```

---

### Step 2 — Clone the Repository

```bash
# Open Command Prompt
# Navigate to your preferred drive (Samsung 980 PRO recommended)
E:

# Clone the repo
git clone https://github.com/YOUR_USERNAME/AI-VideoClipper.git

# Go into the project folder
cd AI-VideoClipper
```

---

### Step 3 — Create Virtual Environment

```bash
# Inside AI-VideoClipper folder
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# You should now see (venv) at the start of your terminal
(venv) E:\AI-VideoClipper>
```

---

### Step 4 — Install Python Dependencies

```bash
# Install PyTorch with CUDA 11.8 support FIRST
(venv) pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Install all other dependencies
(venv) pip install -r requirements.txt
```

> ⚠️ **Note:** Total download is approximately 3–5GB. Make sure you have a stable internet connection.

---

### Step 5 — Verify Installation

```bash
(venv) python verify.py
```

Expected output:
```
✅ PyTorch: 2.7.1+cu118
✅ CUDA Available: True
✅ GPU: NVIDIA GeForce GTX 1660 Ti
✅ Whisper: Ready
✅ MoviePy: Ready
✅ Streamlit: Ready
✅ OpenCV: 4.13.0
✅ NumPy: 2.4.4

🎉 ALL SYSTEMS GO!
```

---

### Step 6 — Create Required Folders

```bash
mkdir input_videos
mkdir output_clips
mkdir models
```

---

## 🚀 How to Run

### Run the UI (Recommended)

```bash
# Make sure venv is activated
(venv) E:\AI-VideoClipper> streamlit run ui.py
```

Browser opens automatically at:
```
Local URL:   http://localhost:8501
Network URL: http://192.168.x.x:8501
```

### Run via Command Line

```bash
# Basic usage
(venv) python clipper.py input_videos/my_video.mp4

# With options
(venv) python clipper.py input_videos/my_video.mp4 \
  --clips 5 \
  --duration 60 \
  --model large \
  --vertical

# All options
python clipper.py --help
```

---

## ⚙️ How It Works

### Full Pipeline

```
┌─────────────────────────────────────────────────────────┐
│                    VIDEO INPUT                          │
│         (Upload file  OR  YouTube URL)                  │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│              STEP 1: TRANSCRIPTION                      │
│    Whisper Large runs on GTX 1660Ti GPU                 │
│    Converts speech → text with exact timestamps         │
│    Output: [{start, end, text}, ...]                    │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│              STEP 2: AI ANALYSIS                        │
│    Ollama + Llama3 reads full transcript                │
│    Finds N most engaging/viral moments                  │
│    Assigns virality score (0–100) to each               │
│    Output: [{start, end, title, score}, ...]            │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│         STEP 3: CLIP CUTTING + PROCESSING               │
│    For each clip:                                       │
│    ├── FFmpeg cuts raw clip from source video           │
│    ├── Speed change applied (0.5x–2x)                   │
│    ├── Platform optimization (Shorts/Reels/Normal)      │
│    └── Subtitles burned in (if enabled)                 │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│           STEP 4: THUMBNAIL GENERATION                  │
│    Extract best frame from each clip                    │
│    Add title overlay + virality score badge             │
│    Save as 1280×720 (or 1080×1920 for vertical)         │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│                    OUTPUT                               │
│    output_clips/videoname_timestamp/                    │
│    ├── clips/clip_01_title.mp4                          │
│    ├── clips/clip_02_title.mp4                          │
│    ├── thumbnails/thumb_01_title.jpg                    │
│    ├── transcript.txt                                   │
│    └── results.json                                     │
└─────────────────────────────────────────────────────────┘
```

---

## 📚 Module Reference

### `transcriber.py`
Handles all Whisper transcription.

| Function | Description |
|----------|-------------|
| `transcribe_video(path, model_size)` | Transcribes video, returns segments list |
| `format_transcript(segments)` | Formats segments to readable text |
| `save_transcript(segments, path)` | Saves transcript to .txt file |

**Whisper models available:**
| Model | VRAM | Speed | Quality |
|-------|------|-------|---------|
| tiny | 1GB | ⚡⚡⚡ | Low |
| base | 1GB | ⚡⚡⚡ | Decent |
| small | 2GB | ⚡⚡ | Good |
| medium | 5GB | ⚡ | Great |
| large | 6GB | Normal | Best ✅ |

---

### `analyzer.py`
Uses Ollama to find best clip moments.

| Function | Description |
|----------|-------------|
| `check_ollama()` | Verify Ollama is running |
| `find_best_moments(transcript, num_clips, clip_duration)` | Returns best clip timestamps |
| `score_clips(clips)` | Sorts clips by virality score |
| `fallback_clips(transcript, n, duration)` | Equal-split fallback if AI fails |

---

### `cutter.py`
Orchestrates the full clip processing pipeline.

| Function | Description |
|----------|-------------|
| `cut_and_process_clip(...)` | Full pipeline for single clip |
| `cut_all_clips(...)` | Process all clips in sequence |
| `get_video_info(path)` | Returns duration, size, resolution |

---

### `subtitler.py`
Generates and burns styled subtitles.

| Function | Description |
|----------|-------------|
| `generate_ass(segments, ...)` | Creates ASS subtitle file with full styling |
| `burn_subtitles(input, output, segments, ...)` | Burns subtitles into video |
| `get_subtitle_preview(segments, start, end)` | Returns preview text |

**Subtitle options:**

| Setting | Options |
|---------|---------|
| Font | Arial, Impact, Roboto, Comic Sans, Bebas Neue, Times New Roman |
| Color | White, Yellow, Black, Red, Green, Blue, Cyan, Pink |
| Outline | Black, White, None |
| Size | Small (14px), Medium (20px), Large (28px) |
| Position | Bottom Center, Top Center, Middle Center |

---

### `thumbnailer.py`
Generates styled thumbnails for each clip.

| Function | Description |
|----------|-------------|
| `generate_thumbnail(clip_path, title, ...)` | Creates styled thumbnail JPG |
| `extract_best_frame(video_path, timestamp)` | Extracts frame at timestamp |
| `generate_all_thumbnails(clips, platform)` | Batch generate all thumbnails |

**Thumbnail sizes:**
| Platform | Size |
|----------|------|
| Normal | 1280 × 720 |
| YouTube Shorts | 1080 × 1920 |
| Instagram Reels | 1080 × 1920 |

---

### `platform_optimizer.py`
Platform-specific video optimization + speed control.

| Function | Description |
|----------|-------------|
| `optimize_for_platform(input, output, platform, speed)` | Full optimization |
| `apply_speed(input, output, speed)` | Speed change with pitch correction |
| `process_clip(input, output, platform, speed)` | Combined speed + platform |

**Platform specs:**
| Platform | Resolution | Max Duration | Video Bitrate | Audio |
|----------|-----------|--------------|--------------|-------|
| Normal | Original | None | 5Mbps | 192kbps |
| YouTube Shorts | 1080×1920 | 60s | 8Mbps | 192kbps 48kHz |
| Instagram Reels | 1080×1920 | 90s | 3.5Mbps | 128kbps 44.1kHz |

**Speed options:**
| Label | Multiplier | Use Case |
|-------|-----------|---------|
| 0.5x Slow motion | 0.5 | Dramatic moments |
| 0.75x Slightly slow | 0.75 | Emotional scenes |
| 1x Normal | 1.0 | Default |
| 1.5x Slightly fast | 1.5 | Energy boost |
| 2x Fast | 2.0 | Quick highlights |

---

### `downloader.py`
YouTube and URL video downloader.

| Function | Description |
|----------|-------------|
| `get_yt_info(url)` | Fetch video metadata without downloading |
| `download_yt(url, folder, progress_ph)` | Download video with live progress |

**Supported sites:** YouTube, Instagram, TikTok, Twitter/X, Facebook, Vimeo, Reddit and 1000+ more via yt-dlp.

---

## 🖥️ UI Guide

### Upload & Generate Tab

```
┌──────────────────────────────────────────────────┐
│  Drop video here  [Upload button]                │
│  Or enter full file path [text input]            │
│  📁 path/to/video.mp4                            │
├──────────────────────────────────────────────────┤
│  ⚙️ CLIP SETTINGS                                │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────┐│
│  │ 🎬 Clips │ │ ⏱️ Dur   │ │ 📱 Plat  │ │ ⚡ Sp ││
│  │ slider   │ │ slider   │ │ dropdown │ │ drop ││
│  │   [5]    │ │  [60s]   │ │ [Normal] │ │ [1x] ││
│  └──────────┘ └──────────┘ └──────────┘ └──────┘│
├──────────────────────────────────────────────────┤
│  🎨 OUTPUT OPTIONS                               │
│  ┌────────────┐ ┌────────────┐ ┌──────────────┐ │
│  │ 📝 Subs    │ │ 🖼️ Thumbs  │ │ 📊 Summary   │ │
│  │ toggle     │ │ toggle     │ │ 5 clips      │ │
│  │ font/color │ │            │ │ 60s · Normal │ │
│  └────────────┘ └────────────┘ └──────────────┘ │
├──────────────────────────────────────────────────┤
│  📹 video.mp4 · 18m · 17.3MB                    │
│  🎬 5 clips  ⏱️ 60s  📱 Normal  ⚡ 1x           │
├──────────────────────────────────────────────────┤
│  [🚀 Generate clips]                             │
└──────────────────────────────────────────────────┘
```

### Sidebar Settings

```
WHISPER MODEL     → tiny / base / small / medium / large
CLIP SETTINGS     → Number of clips (1–15) · Duration (15–180s)
SPEED CONTROL     → 0.5x / 0.75x / 1x / 1.5x / 2x
PLATFORM          → Normal / YouTube Shorts / Instagram Reels
SUBTITLES         → Toggle + Font / Color / Outline / Size / Position
THUMBNAILS        → Toggle on/off
OUTPUT FOLDER     → output_clips (customizable)
SYSTEM CHECK      → Verify all tools are ready
```

### Results Tab

Each clip card shows:
- Video preview player
- Virality score (0–100) with color bar
- Thumbnail preview
- Individual download button (clip + thumbnail)
- Download ALL as ZIP

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| `CUDA Available: False` | Reinstall CUDA 11.8, restart PC |
| `ffmpeg not found` | Re-add `C:\ffmpeg\bin` to system PATH |
| `ollama connection refused` | Start Ollama from system tray |
| `No module named whisper` | `pip install openai-whisper` |
| `No module named cv2` | `pip install opencv-python` |
| `YouTube download fails` | `pip install --upgrade yt-dlp` |
| `Subtitles not showing` | Check FFmpeg version is 6.x+ |
| `Thumbnail blank/black` | Video too short to extract frame |
| `Clips not cutting correctly` | Check source video isn't corrupted |
| `venv not activating` | Run `Set-ExecutionPolicy RemoteSigned` in PowerShell |

### Check System Status

```bash
(venv) python verify.py
```

### Test Individual Modules

```bash
# Test transcriber
(venv) python transcriber.py

# Test platform optimizer
(venv) python platform_optimizer.py

# Test subtitler
(venv) python subtitler.py

# Test thumbnailer
(venv) python thumbnailer.py
```

---

## 📦 Dependencies

Full list in `requirements.txt`:

```
openai-whisper       # Whisper transcription
moviepy              # Video editing utilities
requests             # HTTP for Ollama API
transformers         # HuggingFace models
streamlit            # Web UI framework
opencv-python        # Computer vision / frame extraction
numpy                # Numerical computing
pillow               # Image processing (thumbnails)
tqdm                 # Progress bars
python-dotenv        # Environment variables
torch                # PyTorch deep learning
torchvision          # Vision utilities
torchaudio           # Audio processing
setuptools-rust      # Rust build tools
yt-dlp               # YouTube downloader
imageio              # Image I/O
imageio-ffmpeg       # FFmpeg bridge
matplotlib           # Plotting utilities
```

Install all:
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install -r requirements.txt
```

---

## 📝 Changelog

### v1.3.0 — Current
- ✅ Added clip settings panel on main screen (number of clips + duration sliders)
- ✅ Fixed video info card to reflect main screen slider values in real time
- ✅ Added clip settings panel to YouTube tab as well
- ✅ Added output options (subtitles + thumbnails) directly on main screen
- ✅ Added summary card showing all selected options before generating

### v1.2.0
- ✅ Added subtitle support with ASS format (font / color / size / position / bold)
- ✅ Added thumbnail generator with styled overlays
- ✅ Added platform optimizer (YouTube Shorts / Instagram Reels / Normal)
- ✅ Added speed control (0.5x–2x) with audio pitch correction
- ✅ Updated cutter.py to connect all modules in sequence

### v1.1.0
- ✅ Added YouTube URL download with live progress bar
- ✅ Auto-starts pipeline after download completes
- ✅ Added live pipeline progress UI (step-by-step with percentages)
- ✅ Added virality score per clip
- ✅ Added Download ALL as ZIP

### v1.0.0
- ✅ Initial release
- ✅ Video upload + file path input
- ✅ Whisper transcription (GPU accelerated)
- ✅ Ollama AI moment finding
- ✅ FFmpeg clip cutting
- ✅ Streamlit UI with dark theme

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 👤 Author

Built and tested on ASUS TUF Gaming A15 (Ryzen 9 4900H · GTX 1660Ti · 16GB RAM · Samsung 980 PRO 1TB)

---

*Last updated: July 2026*
