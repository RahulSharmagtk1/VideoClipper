"""
🖼️ Thumbnailer Module
Generates styled thumbnail images for each clip
Extracts best frame + adds title overlay + virality score badge
"""

import os
import subprocess
import json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import textwrap


# ── Constants ─────────────────────────────────────────────

THUMB_W = 1280
THUMB_H = 720

# Vertical thumbnail for Shorts/Reels
THUMB_W_VERT = 1080
THUMB_H_VERT = 1920

# Color palette
COLORS = {
    "bg_dark":    (10,  10,  20,  200),
    "purple":     (108, 99,  255, 255),
    "green":      (52,  211, 153, 255),
    "amber":      (251, 191, 36,  255),
    "red":        (248, 113, 113, 255),
    "white":      (255, 255, 255, 255),
    "black":      (0,   0,   0,   255),
    "dark_panel": (13,  13,  28,  220),
}


# ── Frame extraction ──────────────────────────────────────

def extract_best_frame(video_path, timestamp=None, output_path=None):
    """
    Extract the best frame from a video clip.
    If timestamp not given, picks the middle of the clip.
    """
    if output_path is None:
        output_path = video_path.replace('.mp4', '_thumb_raw.jpg')

    # Get video duration
    cmd_probe = [
        'ffprobe', '-v', 'quiet',
        '-print_format', 'json',
        '-show_format',
        video_path
    ]
    result = subprocess.run(cmd_probe, capture_output=True, text=True)
    try:
        info     = json.loads(result.stdout)
        duration = float(info['format']['duration'])
    except:
        duration = 5.0

    # Pick timestamp — prefer 20% into clip (usually a good moment)
    if timestamp is None:
        timestamp = duration * 0.2

    # Extract frame using FFmpeg
    cmd = [
        'ffmpeg',
        '-ss', str(timestamp),
        '-i', video_path,
        '-frames:v', '1',
        '-q:v', '2',
        '-y',
        output_path
    ]
    subprocess.run(cmd, capture_output=True)

    if os.path.exists(output_path):
        return output_path
    return None


# ── Score badge ───────────────────────────────────────────

def get_score_color(score):
    """Return color based on virality score"""
    if score >= 75:
        return COLORS['green']
    elif score >= 50:
        return COLORS['amber']
    else:
        return COLORS['red']


# ── Main thumbnail generator ──────────────────────────────

def generate_thumbnail(
    clip_path,
    title,
    clip_number,
    virality_score=75,
    platform="Normal",
    output_path=None,
):
    """
    Generate a styled thumbnail for a clip.

    Args:
        clip_path      : path to the clip MP4
        title          : clip title text
        clip_number    : clip number (1, 2, 3…)
        virality_score : 0–100 score
        platform       : "Normal" / "YouTube Shorts" / "Instagram Reels"
        output_path    : where to save thumbnail

    Returns:
        output_path on success, None on failure
    """
    if output_path is None:
        base = os.path.splitext(clip_path)[0]
        output_path = base + "_thumbnail.jpg"

    # Determine thumbnail size
    is_vertical = platform in ("YouTube Shorts", "Instagram Reels")
    w = THUMB_W_VERT if is_vertical else THUMB_W
    h = THUMB_H_VERT if is_vertical else THUMB_H

    # ── Step 1: Extract frame ──────────────────────────
    raw_frame_path = clip_path.replace('.mp4', '_raw_frame.jpg')
    frame = extract_best_frame(clip_path, output_path=raw_frame_path)

    if frame is None:
        print(f"  ⚠️  Could not extract frame from {clip_path}")
        _generate_fallback_thumbnail(output_path, title, clip_number, virality_score, w, h)
        return output_path

    # ── Step 2: Open and resize frame ─────────────────
    try:
        img = Image.open(frame).convert("RGBA")
    except Exception as e:
        print(f"  ⚠️  Could not open frame: {e}")
        _generate_fallback_thumbnail(output_path, title, clip_number, virality_score, w, h)
        return output_path

    # Resize to thumbnail size (crop to fill)
    img_ratio   = img.width / img.height
    thumb_ratio = w / h

    if img_ratio > thumb_ratio:
        new_h = h
        new_w = int(h * img_ratio)
    else:
        new_w = w
        new_h = int(w / img_ratio)

    img = img.resize((new_w, new_h), Image.LANCZOS)

    # Center crop
    left = (new_w - w) // 2
    top  = (new_h - h) // 2
    img  = img.crop((left, top, left + w, top + h))

    # ── Step 3: Add dark overlay ───────────────────────
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw    = ImageDraw.Draw(overlay)

    # Bottom gradient panel
    panel_h = int(h * 0.40)
    for i in range(panel_h):
        alpha = int(200 * (i / panel_h))
        draw.rectangle(
            [(0, h - panel_h + i), (w, h - panel_h + i + 1)],
            fill=(10, 10, 20, alpha)
        )

    # Top left clip number badge
    badge_size = 70 if not is_vertical else 90
    draw.ellipse(
        [(20, 20), (20 + badge_size, 20 + badge_size)],
        fill=COLORS['purple']
    )

    # Score badge top right
    sc = get_score_color(virality_score)
    score_badge_w = 110 if not is_vertical else 140
    score_badge_h = 44  if not is_vertical else 56
    draw.rounded_rectangle(
        [(w - score_badge_w - 16, 16),
         (w - 16, 16 + score_badge_h)],
        radius=22,
        fill=sc
    )

    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img)

    # ── Step 4: Add text ───────────────────────────────
    # Try to load fonts — fallback to default if not found
    def load_font(size):
        font_paths = [
            "C:/Windows/Fonts/arialbd.ttf",
            "C:/Windows/Fonts/arial.ttf",
            "C:/Windows/Fonts/impact.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        ]
        for fp in font_paths:
            if os.path.exists(fp):
                try:
                    return ImageFont.truetype(fp, size)
                except:
                    continue
        return ImageFont.load_default()

    font_large  = load_font(52 if not is_vertical else 68)
    font_medium = load_font(32 if not is_vertical else 42)
    font_small  = load_font(22 if not is_vertical else 30)

    # Clip number in badge
    num_text = str(clip_number)
    draw.text(
        (20 + badge_size // 2, 20 + badge_size // 2),
        num_text,
        font=font_medium,
        fill=COLORS['white'],
        anchor="mm"
    )

    # Score in badge
    score_text = f"⭐ {virality_score}"
    draw.text(
        (w - score_badge_w // 2 - 16, 16 + score_badge_h // 2),
        score_text,
        font=font_small,
        fill=COLORS['white'],
        anchor="mm"
    )

    # Title text — wrap if too long
    max_chars = 35 if not is_vertical else 25
    wrapped   = textwrap.wrap(title, width=max_chars)
    if len(wrapped) > 2:
        wrapped = wrapped[:2]
        wrapped[-1] = wrapped[-1][:max_chars-3] + "…"

    line_h = 60 if not is_vertical else 78
    total_text_h = len(wrapped) * line_h
    text_y_start = h - 32 - total_text_h

    for i, line in enumerate(wrapped):
        y = text_y_start + i * line_h
        # Shadow
        draw.text((22, y + 2), line, font=font_large, fill=(0, 0, 0, 180))
        # Main text
        draw.text((20, y), line, font=font_large, fill=COLORS['white'])

    # Platform badge bottom right
    plat_labels = {
        "YouTube Shorts":   ("▶ Shorts",  COLORS['red']),
        "Instagram Reels":  ("◉ Reels",   COLORS['purple']),
        "Normal":           ("🎬 Clip",    COLORS['dark_panel']),
    }
    plat_text, plat_color = plat_labels.get(platform, ("🎬 Clip", COLORS['dark_panel']))
    plat_w = 130 if not is_vertical else 160
    plat_h = 36  if not is_vertical else 46
    draw.rounded_rectangle(
        [(w - plat_w - 16, h - plat_h - 16),
         (w - 16, h - 16)],
        radius=18,
        fill=plat_color
    )
    draw.text(
        (w - plat_w // 2 - 16, h - plat_h // 2 - 16),
        plat_text,
        font=font_small,
        fill=COLORS['white'],
        anchor="mm"
    )

    # ── Step 5: Add purple top border ─────────────────
    border_h = 5
    draw.rectangle([(0, 0), (w, border_h)], fill=COLORS['purple'])

    # ── Step 6: Save ──────────────────────────────────
    img_rgb = img.convert("RGB")
    img_rgb.save(output_path, "JPEG", quality=92)

    # Cleanup raw frame
    if os.path.exists(raw_frame_path):
        os.remove(raw_frame_path)

    print(f"  ✅ Thumbnail saved: {os.path.basename(output_path)}")
    return output_path


def _generate_fallback_thumbnail(output_path, title, clip_number, score, w, h):
    """
    Fallback thumbnail when frame extraction fails —
    generates a styled dark card with title text.
    """
    img  = Image.new("RGB", (w, h), color=(10, 10, 20))
    draw = ImageDraw.Draw(img)

    # Purple gradient stripes
    for i in range(0, w, 40):
        alpha_val = 15 + (i % 80)
        draw.line([(i, 0), (i, h)], fill=(108, 99, 255), width=1)

    # Center text
    draw.text(
        (w // 2, h // 2 - 40),
        f"#{clip_number}",
        fill=(108, 99, 255),
        anchor="mm"
    )
    draw.text(
        (w // 2, h // 2 + 20),
        title[:40],
        fill=(255, 255, 255),
        anchor="mm"
    )
    draw.text(
        (w // 2, h // 2 + 60),
        f"Score: {score}/100",
        fill=(52, 211, 153),
        anchor="mm"
    )

    # Border
    draw.rectangle([(0,0),(w,4)],    fill=(108, 99, 255))
    draw.rectangle([(0,h-4),(w,h)],  fill=(108, 99, 255))

    img.save(output_path, "JPEG", quality=88)
    return output_path


# ── Batch generate ────────────────────────────────────────

def generate_all_thumbnails(clips, platform="Normal", thumb_folder="thumbnails"):
    """
    Generate thumbnails for all clips.
    Returns updated clips list with thumbnail_path added.
    """
    os.makedirs(thumb_folder, exist_ok=True)
    print(f"\n🖼️  Generating {len(clips)} thumbnails…")

    for clip in clips:
        clip_path = clip.get('output_path','')
        if not clip_path or not os.path.exists(clip_path):
            continue

        fname  = f"thumb_{clip.get('clip_number',1):02d}.jpg"
        output = os.path.join(thumb_folder, fname)

        result = generate_thumbnail(
            clip_path      = clip_path,
            title          = clip.get('title', f"Clip {clip.get('clip_number',1)}"),
            clip_number    = clip.get('clip_number', 1),
            virality_score = clip.get('virality_score', 70),
            platform       = platform,
            output_path    = output,
        )
        clip['thumbnail_path'] = result

    print(f"✅ All thumbnails generated → {thumb_folder}/")
    return clips


# ── Quick test ────────────────────────────────────────────
if __name__ == "__main__":
    print("🖼️  Thumbnailer module loaded")
    print(f"   Thumbnail size (Normal):   {THUMB_W}×{THUMB_H}")
    print(f"   Thumbnail size (Vertical): {THUMB_W_VERT}×{THUMB_H_VERT}")
    print("   Run generate_thumbnail() with a real video path to test")
