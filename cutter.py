"""
✂️ Cutter Module
Cuts clips from video and applies all post-processing:
  - Speed change
  - Platform optimization (Shorts / Reels / Normal)
  - Subtitle burning (font / color / size / position)
  - Thumbnail generation
"""

import os
import subprocess
import json
import shutil

from subtitler         import burn_subtitles
from thumbnailer       import generate_thumbnail
from platform_optimizer import process_clip


# ── FFmpeg check ──────────────────────────────────────────

def check_ffmpeg():
    try:
        r = subprocess.run(['ffmpeg','-version'], capture_output=True)
        if r.returncode == 0:
            print("✅ FFmpeg ready")
            return True
    except FileNotFoundError:
        pass
    print("❌ FFmpeg not found — please install it")
    return False


# ── Video info ────────────────────────────────────────────

def get_video_info(video_path):
    cmd = [
        'ffprobe','-v','quiet',
        '-print_format','json',
        '-show_streams','-show_format',
        video_path
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        d    = json.loads(r.stdout)
        dur  = float(d['format']['duration'])
        size = int(d['format']['size']) / (1024*1024)
        m, s = int(dur//60), int(dur%60)
        return {'duration': dur, 'size_mb': round(size,1), 'duration_str': f"{m}m {s}s"}
    except:
        return {'duration': 0, 'size_mb': 0, 'duration_str': 'Unknown'}


# ── Raw clip cut ──────────────────────────────────────────

def cut_raw_clip(input_video, start, end, output_path):
    """
    Cut a raw clip from the source video.
    No filters applied — just a clean cut.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    cmd = [
        'ffmpeg',
        '-i', input_video,
        '-ss', str(start),
        '-to', str(end),
        '-c:v', 'libx264',
        '-c:a', 'aac',
        '-preset', 'fast',
        '-crf', '23',
        '-y',
        output_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0:
        return output_path
    else:
        print(f"  ❌ Cut failed: {result.stderr[-200:]}")
        return None


# ── Full clip pipeline ────────────────────────────────────

def cut_and_process_clip(
    input_video,
    clip,
    clips_folder,
    segments        = None,
    # Speed
    speed           = 1.0,
    # Platform
    platform        = "Normal",
    # Subtitles
    add_subtitles   = False,
    font_name       = "Arial",
    font_size       = "Medium",
    font_color      = "White",
    outline_color   = "Black",
    position        = "Bottom Center",
    bold            = False,
    # Thumbnails
    add_thumbnail   = False,
    thumb_folder    = "thumbnails",
):
    """
    Full pipeline for a single clip:
    1. Cut raw clip
    2. Apply speed + platform optimization
    3. Burn subtitles (optional)
    4. Generate thumbnail (optional)

    Returns updated clip dict with output_path and thumbnail_path.
    """
    os.makedirs(clips_folder, exist_ok=True)
    os.makedirs(thumb_folder, exist_ok=True)

    num   = clip.get('clip_number', 1)
    start = clip['start']
    end   = clip['end']
    title = clip.get('title', f'Clip {num}')
    score = clip.get('virality_score', 50)

    # Build safe filename base
    safe  = "".join(c for c in title if c.isalnum() or c in ' -_').strip().replace(' ','_')[:28]
    base  = f"clip_{num:02d}_{safe}"

    raw_path      = os.path.join(clips_folder, f"{base}_raw.mp4")
    platform_path = os.path.join(clips_folder, f"{base}_platform.mp4")
    final_path    = os.path.join(clips_folder, f"{base}.mp4")

    print(f"\n🎬 Processing clip {num}: {title}")
    print(f"   ⏱️  {start}s → {end}s  |  ⚡ {speed}x  |  📱 {platform}")

    # ── Step 1: Cut raw ───────────────────────────────
    raw = cut_raw_clip(input_video, start, end, raw_path)
    if raw is None:
        clip['output_path']     = None
        clip['output_filename'] = None
        clip['thumbnail_path']  = None
        return clip

    # ── Step 2: Speed + Platform ──────────────────────
    processed = process_clip(
        input_video  = raw_path,
        output_video = platform_path,
        platform     = platform,
        speed        = speed,
    )

    # ── Step 3: Subtitles ─────────────────────────────
    if add_subtitles and segments:
        print(f"  📝 Burning subtitles ({font_name} · {font_color} · {position})…")
        sub_result = burn_subtitles(
            input_video   = platform_path,
            output_video  = final_path,
            segments      = segments,
            clip_start    = start,
            clip_end      = end,
            font_name     = font_name,
            font_size     = font_size,
            font_color    = font_color,
            outline_color = outline_color,
            position      = position,
            bold          = bold,
        )
        if sub_result is None:
            shutil.copy(platform_path, final_path)
    else:
        shutil.copy(platform_path, final_path)

    # Cleanup intermediate files
    for p in [raw_path, platform_path]:
        if os.path.exists(p) and p != final_path:
            os.remove(p)

    # ── Step 4: Thumbnail ─────────────────────────────
    thumb_path = None
    if add_thumbnail and os.path.exists(final_path):
        thumb_fname = f"thumb_{num:02d}_{safe}.jpg"
        thumb_out   = os.path.join(thumb_folder, thumb_fname)
        print(f"  🖼️  Generating thumbnail…")
        thumb_path = generate_thumbnail(
            clip_path      = final_path,
            title          = title,
            clip_number    = num,
            virality_score = score,
            platform       = platform,
            output_path    = thumb_out,
        )

    # ── Update clip dict ──────────────────────────────
    if os.path.exists(final_path):
        size = os.path.getsize(final_path) / (1024*1024)
        print(f"  ✅ Done: {base}.mp4 ({size:.1f} MB)")
        clip['output_path']     = final_path
        clip['output_filename'] = f"{base}.mp4"
        clip['thumbnail_path']  = thumb_path
    else:
        clip['output_path']     = None
        clip['output_filename'] = None
        clip['thumbnail_path']  = None

    return clip


# ── Batch cut all clips ───────────────────────────────────

def cut_all_clips(
    input_video,
    clips,
    clips_folder,
    segments        = None,
    speed           = 1.0,
    platform        = "Normal",
    add_subtitles   = False,
    font_name       = "Arial",
    font_size       = "Medium",
    font_color      = "White",
    outline_color   = "Black",
    position        = "Bottom Center",
    bold            = False,
    add_thumbnail   = False,
    thumb_folder    = "thumbnails",
    progress_cb     = None,        # optional callback(clip_num, total)
):
    """
    Process all clips in sequence.
    Returns (successful, failed) lists.
    """
    successful = []
    failed     = []
    total      = len(clips)

    print(f"\n✂️  Cutting {total} clips…")
    print(f"📁 Output: {clips_folder}\n")

    for i, clip in enumerate(clips):
        if progress_cb:
            progress_cb(i, total)

        result = cut_and_process_clip(
            input_video   = input_video,
            clip          = clip,
            clips_folder  = clips_folder,
            segments      = segments,
            speed         = speed,
            platform      = platform,
            add_subtitles = add_subtitles,
            font_name     = font_name,
            font_size     = font_size,
            font_color    = font_color,
            outline_color = outline_color,
            position      = position,
            bold          = bold,
            add_thumbnail = add_thumbnail,
            thumb_folder  = thumb_folder,
        )

        if result.get('output_path') and os.path.exists(result['output_path']):
            successful.append(result)
        else:
            failed.append(result)

    if progress_cb:
        progress_cb(total, total)

    print(f"\n{'='*40}")
    print(f"✅ Successful: {len(successful)}")
    if failed:
        print(f"❌ Failed:     {len(failed)}")

    return successful, failed
