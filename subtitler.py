"""
📝 Subtitler Module
Generates and burns styled subtitles into video clips
Supports: font style, font color, outline, size, position
"""

import os
import re
import subprocess


# ── Available options ─────────────────────────────────────

FONT_STYLES = {
    "Arial":       "Arial",
    "Impact":      "Impact",
    "Roboto":      "Roboto",
    "Comic Sans":  "Comic Sans MS",
    "Bebas Neue":  "Bebas Neue",
    "Times New Roman": "Times New Roman",
}

FONT_COLORS = {
    "White":  "&H00FFFFFF",
    "Yellow": "&H0000FFFF",
    "Black":  "&H00000000",
    "Red":    "&H000000FF",
    "Green":  "&H0000FF00",
    "Blue":   "&H00FF0000",
    "Cyan":   "&H00FFFF00",
    "Pink":   "&H00FF69B4",
}

OUTLINE_COLORS = {
    "Black": "&H00000000",
    "White": "&H00FFFFFF",
    "None":  "&H00000000",
}

FONT_SIZES = {
    "Small":  14,
    "Medium": 20,
    "Large":  28,
}

POSITIONS = {
    "Bottom Center": 2,   # ASS alignment: bottom-center
    "Top Center":    8,   # ASS alignment: top-center
    "Middle Center": 5,   # ASS alignment: middle-center
}


# ── SRT generation ────────────────────────────────────────

def seconds_to_srt_time(seconds):
    """Convert float seconds to SRT timestamp format"""
    h   = int(seconds // 3600)
    m   = int((seconds % 3600) // 60)
    s   = int(seconds % 60)
    ms  = int((seconds % 1) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def generate_srt(segments, clip_start, clip_end, output_path):
    """
    Generate SRT subtitle file for a clip.
    Only includes segments that fall within clip_start → clip_end.
    Timestamps are adjusted relative to clip start.
    """
    srt_lines = []
    index     = 1

    for seg in segments:
        seg_start = seg['start']
        seg_end   = seg['end']
        text      = seg['text'].strip()

        if not text:
            continue

        # Check if segment overlaps with clip window
        if seg_end < clip_start or seg_start > clip_end:
            continue

        # Clamp to clip boundaries and adjust to relative time
        rel_start = max(seg_start - clip_start, 0)
        rel_end   = min(seg_end   - clip_start, clip_end - clip_start)

        if rel_end <= rel_start:
            continue

        srt_lines.append(str(index))
        srt_lines.append(
            f"{seconds_to_srt_time(rel_start)} --> {seconds_to_srt_time(rel_end)}"
        )
        srt_lines.append(text)
        srt_lines.append("")
        index += 1

    if not srt_lines:
        return None

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(srt_lines))

    return output_path


def generate_ass(segments, clip_start, clip_end, output_path,
                 font_name="Arial", font_size=20,
                 font_color="White", outline_color="Black",
                 position="Bottom Center", outline_size=2,
                 bold=False):
    """
    Generate ASS subtitle file with full styling support.
    ASS format allows font, color, size, position, bold.
    """
    fc  = FONT_COLORS.get(font_color,  "&H00FFFFFF")
    oc  = OUTLINE_COLORS.get(outline_color, "&H00000000")
    aln = POSITIONS.get(position, 2)
    fn  = FONT_STYLES.get(font_name, "Arial")
    fs  = FONT_SIZES.get(font_size, 20) if isinstance(font_size, str) else font_size
    bd  = -1 if bold else 0
    ol  = 0 if outline_color == "None" else outline_size

    # ASS header
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,{fn},{fs},{fc},&H000000FF,{oc},&H00000000,{bd},0,0,0,100,100,0,0,1,{ol},0,{aln},20,20,30,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    events = []
    for seg in segments:
        seg_start = seg['start']
        seg_end   = seg['end']
        text      = seg['text'].strip()

        if not text:
            continue
        if seg_end < clip_start or seg_start > clip_end:
            continue

        rel_start = max(seg_start - clip_start, 0)
        rel_end   = min(seg_end   - clip_start, clip_end - clip_start)

        if rel_end <= rel_start:
            continue

        def to_ass_time(s):
            h  = int(s // 3600)
            m  = int((s % 3600) // 60)
            sc = s % 60
            return f"{h}:{m:02d}:{sc:05.2f}"

        events.append(
            f"Dialogue: 0,{to_ass_time(rel_start)},{to_ass_time(rel_end)},"
            f"Default,,0,0,0,,{text}"
        )

    if not events:
        return None

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(header)
        f.write("\n".join(events))

    return output_path


# ── Burn subtitles into video ─────────────────────────────

def burn_subtitles(
    input_video,
    output_video,
    segments,
    clip_start,
    clip_end,
    font_name="Arial",
    font_size="Medium",
    font_color="White",
    outline_color="Black",
    position="Bottom Center",
    bold=False,
):
    """
    Burns styled subtitles directly into the video.
    Uses ASS format for full styling control.

    Args:
        input_video  : path to the clip (already cut)
        output_video : path for output with subtitles
        segments     : Whisper segments list
        clip_start   : start time of clip in original video
        clip_end     : end time of clip in original video
        font_name    : key from FONT_STYLES dict
        font_size    : key from FONT_SIZES dict ("Small"/"Medium"/"Large")
        font_color   : key from FONT_COLORS dict
        outline_color: key from OUTLINE_COLORS dict
        position     : key from POSITIONS dict
        bold         : True/False

    Returns:
        output_video path on success, None on failure
    """
    # Generate ASS subtitle file
    ass_path = input_video.replace('.mp4', '_subs.ass')

    result = generate_ass(
        segments    = segments,
        clip_start  = clip_start,
        clip_end    = clip_end,
        output_path = ass_path,
        font_name   = font_name,
        font_size   = font_size,
        font_color  = font_color,
        outline_color = outline_color,
        position    = position,
        bold        = bold,
    )

    if result is None:
        print(f"  ⚠️  No subtitles found for this clip segment")
        # Just copy the file as-is
        import shutil
        shutil.copy(input_video, output_video)
        return output_video

    # Escape path for ffmpeg (Windows backslashes)
    ass_escaped = ass_path.replace('\\', '/').replace(':', '\\:')

    # Burn ASS subtitles into video using FFmpeg
    cmd = [
        'ffmpeg',
        '-i', input_video,
        '-vf', f"ass={ass_escaped}",
        '-c:v', 'libx264',
        '-c:a', 'copy',
        '-preset', 'fast',
        '-crf', '23',
        '-y',
        output_video
    ]

    proc = subprocess.run(cmd, capture_output=True, text=True)

    # Clean up ASS file
    if os.path.exists(ass_path):
        os.remove(ass_path)

    if proc.returncode == 0:
        print(f"  ✅ Subtitles burned: {os.path.basename(output_video)}")
        return output_video
    else:
        print(f"  ❌ Subtitle burn failed: {proc.stderr[-300:]}")
        return None


# ── Subtitle preview (text only) ─────────────────────────

def get_subtitle_preview(segments, clip_start, clip_end, max_lines=5):
    """
    Returns a preview of what subtitles will look like for a clip.
    Used in the UI to show subtitle text before processing.
    """
    lines = []
    for seg in segments:
        if seg['end'] < clip_start or seg['start'] > clip_end:
            continue
        text = seg['text'].strip()
        if text:
            lines.append(text)
        if len(lines) >= max_lines:
            break
    return " … ".join(lines) if lines else "No speech detected in this segment"


# ── Utility ───────────────────────────────────────────────

def get_font_options():
    return list(FONT_STYLES.keys())

def get_color_options():
    return list(FONT_COLORS.keys())

def get_outline_options():
    return list(OUTLINE_COLORS.keys())

def get_size_options():
    return list(FONT_SIZES.keys())

def get_position_options():
    return list(POSITIONS.keys())


# ── Quick test ────────────────────────────────────────────
if __name__ == "__main__":
    # Test with dummy segments
    test_segments = [
        {'start': 0.0,  'end': 3.0,  'text': ' Welcome to the video clipper demo.'},
        {'start': 3.0,  'end': 6.5,  'text': ' This is an automatic subtitle test.'},
        {'start': 6.5,  'end': 10.0, 'text': ' The font color and style can be changed.'},
    ]

    ass_out = generate_ass(
        segments      = test_segments,
        clip_start    = 0,
        clip_end      = 10,
        output_path   = "test_subs.ass",
        font_name     = "Impact",
        font_size     = "Large",
        font_color    = "Yellow",
        outline_color = "Black",
        position      = "Bottom Center",
        bold          = True,
    )

    if ass_out:
        print(f"✅ ASS subtitle file created: {ass_out}")
        with open(ass_out) as f:
            print(f.read())
        os.remove(ass_out)
    else:
        print("❌ No subtitles generated")
