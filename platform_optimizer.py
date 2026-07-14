"""
📱 Platform Optimizer Module
Optimizes video clips for specific platforms:
- YouTube Shorts  (1080×1920, max 60s, 8Mbps)
- Instagram Reels (1080×1920, max 90s, 3.5Mbps)
- Normal          (original resolution, no limits)
"""

import os
import subprocess
import json


# ── Platform specs ────────────────────────────────────────

PLATFORM_SPECS = {
    "Normal": {
        "label":       "Normal",
        "resolution":  None,          # Keep original
        "max_duration": None,         # No limit
        "fps":         30,
        "video_bitrate": "5M",
        "audio_bitrate": "192k",
        "audio_rate":  44100,
        "description": "Original resolution, no restrictions",
        "icon":        "🎬",
    },
    "YouTube Shorts": {
        "label":       "YouTube Shorts",
        "resolution":  (1080, 1920),  # 9:16 vertical
        "max_duration": 60,           # Max 60 seconds
        "fps":         30,
        "video_bitrate": "8M",
        "audio_bitrate": "192k",
        "audio_rate":  48000,
        "description": "1080×1920 · max 60s · 8Mbps · 48kHz audio",
        "icon":        "▶️",
    },
    "Instagram Reels": {
        "label":       "Instagram Reels",
        "resolution":  (1080, 1920),  # 9:16 vertical
        "max_duration": 90,           # Max 90 seconds
        "fps":         30,
        "video_bitrate": "3500k",
        "audio_bitrate": "128k",
        "audio_rate":  44100,
        "description": "1080×1920 · max 90s · 3.5Mbps · 44.1kHz audio",
        "icon":        "◉",
    },
}


# ── Helpers ───────────────────────────────────────────────

def get_video_duration(video_path):
    """Get video duration in seconds"""
    cmd = [
        'ffprobe', '-v', 'quiet',
        '-print_format', 'json',
        '-show_format', video_path
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        return float(json.loads(r.stdout)['format']['duration'])
    except:
        return 0.0

def get_video_resolution(video_path):
    """Get video width and height"""
    cmd = [
        'ffprobe', '-v', 'quiet',
        '-print_format', 'json',
        '-show_streams', video_path
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        streams = json.loads(r.stdout)['streams']
        for s in streams:
            if s.get('codec_type') == 'video':
                return s.get('width', 1920), s.get('height', 1080)
    except:
        pass
    return 1920, 1080

def get_platform_names():
    return list(PLATFORM_SPECS.keys())

def get_platform_info(platform):
    return PLATFORM_SPECS.get(platform, PLATFORM_SPECS['Normal'])


# ── Speed change ──────────────────────────────────────────

SPEED_OPTIONS = {
    "0.5x — Slow motion":      0.5,
    "0.75x — Slightly slow":   0.75,
    "1x — Normal":             1.0,
    "1.5x — Slightly fast":    1.5,
    "2x — Fast":               2.0,
}

def get_speed_options():
    return list(SPEED_OPTIONS.keys())

def get_speed_value(speed_label):
    return SPEED_OPTIONS.get(speed_label, 1.0)


def apply_speed(input_video, output_video, speed=1.0):
    """
    Change playback speed of a video.
    Audio pitch is auto-corrected (no chipmunk effect).

    speed < 1.0 = slow motion
    speed > 1.0 = fast forward
    speed = 1.0 = no change (just copies)
    """
    if speed == 1.0:
        import shutil
        shutil.copy(input_video, output_video)
        print(f"  ✅ Speed: 1x (no change)")
        return output_video

    # FFmpeg setpts for video speed, atempo for audio speed
    # atempo only works between 0.5 and 2.0
    # For values outside that range we chain multiple atempo filters
    video_filter = f"setpts={1/speed:.4f}*PTS"

    # Build audio tempo filter chain
    audio_filter = _build_atempo_chain(speed)

    cmd = [
        'ffmpeg',
        '-i', input_video,
        '-filter_complex',
        f"[0:v]{video_filter}[v];[0:a]{audio_filter}[a]",
        '-map', '[v]',
        '-map', '[a]',
        '-c:v', 'libx264',
        '-c:a', 'aac',
        '-preset', 'fast',
        '-crf', '23',
        '-y',
        output_video
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        print(f"  ✅ Speed applied: {speed}x → {os.path.basename(output_video)}")
        return output_video
    else:
        print(f"  ❌ Speed change failed: {result.stderr[-200:]}")
        return input_video

def _build_atempo_chain(speed):
    """
    Build FFmpeg atempo filter chain.
    atempo is limited to 0.5–2.0 so we chain for extreme values.
    """
    filters = []
    remaining = speed

    if speed > 2.0:
        while remaining > 2.0:
            filters.append("atempo=2.0")
            remaining /= 2.0
        filters.append(f"atempo={remaining:.4f}")
    elif speed < 0.5:
        while remaining < 0.5:
            filters.append("atempo=0.5")
            remaining /= 0.5
        filters.append(f"atempo={remaining:.4f}")
    else:
        filters.append(f"atempo={speed:.4f}")

    return ",".join(filters) + "[a]"


# ── Platform optimization ─────────────────────────────────

def optimize_for_platform(
    input_video,
    output_video,
    platform="Normal",
    speed=1.0,
):
    """
    Optimize video for a specific platform.
    Handles: resolution, aspect ratio, fps, bitrate, duration limit, speed.

    Args:
        input_video  : path to input clip
        output_video : path for optimized output
        platform     : "Normal" / "YouTube Shorts" / "Instagram Reels"
        speed        : playback speed multiplier (0.5 / 0.75 / 1.0 / 1.5 / 2.0)

    Returns:
        output_video path
    """
    spec = PLATFORM_SPECS.get(platform, PLATFORM_SPECS['Normal'])
    print(f"\n  📱 Optimizing for: {spec['icon']} {spec['label']}")

    # Build video filter chain
    vf_parts = []

    # ── Resolution / aspect ratio ──────────────────────
    if spec['resolution']:
        tw, th = spec['resolution']
        vf_parts.append(
            f"scale={tw}:{th}:force_original_aspect_ratio=increase,"
            f"crop={tw}:{th}"
        )

    # ── Speed (video pts) ──────────────────────────────
    if speed != 1.0:
        vf_parts.append(f"setpts={1/speed:.4f}*PTS")

    # ── FPS ────────────────────────────────────────────
    vf_parts.append(f"fps={spec['fps']}")

    vf = ",".join(vf_parts) if vf_parts else "copy"

    # ── Duration limit ─────────────────────────────────
    duration_args = []
    if spec['max_duration']:
        duration = get_video_duration(input_video)
        effective_duration = duration / speed if speed != 1.0 else duration
        if effective_duration > spec['max_duration']:
            print(f"  ⚠️  Clip trimmed to {spec['max_duration']}s (platform limit)")
            duration_args = ['-t', str(spec['max_duration'])]

    # ── Audio filter ───────────────────────────────────
    if speed != 1.0:
        af = _build_atempo_chain(speed)
    else:
        af = "aresample=" + str(spec['audio_rate']) + "[a]"

    # ── Build FFmpeg command ───────────────────────────
    cmd = [
        'ffmpeg',
        '-i', input_video,
        *duration_args,
        '-filter_complex', f"[0:v]{vf}[v];[0:a]{af}",
        '-map', '[v]',
        '-map', '[a]',
        '-c:v', 'libx264',
        '-b:v', spec['video_bitrate'],
        '-c:a', 'aac',
        '-b:a', spec['audio_bitrate'],
        '-ar',  str(spec['audio_rate']),
        '-preset', 'fast',
        '-movflags', '+faststart',  # Better streaming
        '-y',
        output_video,
        *duration_args,
    ]

    # Deduplicate duration args
    cmd = [
        'ffmpeg',
        '-i', input_video,
        '-filter_complex', f"[0:v]{vf}[v];[0:a]{af}",
        '-map', '[v]',
        '-map', '[a]',
        '-c:v', 'libx264',
        '-b:v', spec['video_bitrate'],
        '-c:a', 'aac',
        '-b:a', spec['audio_bitrate'],
        '-ar',  str(spec['audio_rate']),
        '-preset', 'fast',
        '-movflags', '+faststart',
        '-y',
        output_video,
    ]
    if duration_args:
        cmd.insert(2, duration_args[0])
        cmd.insert(3, duration_args[1])

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode == 0:
        size = os.path.getsize(output_video) / (1024*1024)
        print(f"  ✅ Platform optimized: {os.path.basename(output_video)} ({size:.1f} MB)")
        return output_video
    else:
        print(f"  ❌ Optimization failed: {result.stderr[-300:]}")
        # Fallback: return input unchanged
        import shutil
        shutil.copy(input_video, output_video)
        return output_video


# ── Process single clip (speed + platform) ───────────────

def process_clip(
    input_video,
    output_video,
    platform="Normal",
    speed=1.0,
):
    """
    One-call function: applies speed change + platform optimization.
    This is the main function called from ui.py for each clip.
    """
    if speed == 1.0 and platform == "Normal":
        import shutil
        shutil.copy(input_video, output_video)
        print(f"  ✅ No changes needed (Normal, 1x speed)")
        return output_video

    return optimize_for_platform(
        input_video  = input_video,
        output_video = output_video,
        platform     = platform,
        speed        = speed,
    )


# ── Quick test ────────────────────────────────────────────
if __name__ == "__main__":
    print("📱 Platform Optimizer loaded")
    print("\nAvailable platforms:")
    for name, spec in PLATFORM_SPECS.items():
        print(f"  {spec['icon']} {name}: {spec['description']}")
    print("\nAvailable speeds:")
    for label, val in SPEED_OPTIONS.items():
        print(f"  {label}: {val}x")
