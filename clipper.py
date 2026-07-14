"""
🎬 Local Video Clipper
Main script to run the full pipeline
"""

import os
import sys
import json
import argparse
from datetime import datetime

from transcriber import transcribe_video, format_transcript, save_transcript
from analyzer import check_ollama, find_best_moments, score_clips
from cutter import check_ffmpeg, cut_all_clips, get_video_info

def print_banner():
    print("""
╔══════════════════════════════════════╗
║     🎬 LOCAL VIDEO CLIPPER v1.0      ║
║   Powered by Whisper + Ollama        ║
╚══════════════════════════════════════╝
    """)

def run_clipper(
    video_path,
    output_folder="output_clips",
    num_clips=5,
    clip_duration=60,
    whisper_model="large",
    vertical=False,
    save_transcript_file=True
):
    """
    Full pipeline:
    1. Transcribe video
    2. AI finds best moments
    3. Cut clips
    4. Save results
    """
    print_banner()

    # ─── Validate input ───────────────────────────────
    if not os.path.exists(video_path):
        print(f"❌ Video not found: {video_path}")
        return None

    # ─── Check dependencies ───────────────────────────
    print("🔍 Checking dependencies...")
    if not check_ffmpeg():
        return None

    # ─── Video info ───────────────────────────────────
    print(f"\n📹 Video: {os.path.basename(video_path)}")
    info = get_video_info(video_path)
    print(f"   ⏱️  Duration: {info['duration_str']}")
    print(f"   💾 Size: {info['size_mb']} MB")

    # ─── Create output folder ─────────────────────────
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    video_name = os.path.splitext(os.path.basename(video_path))[0]
    session_folder = os.path.join(output_folder, f"{video_name}_{timestamp}")
    os.makedirs(session_folder, exist_ok=True)

    # ─── Step 1: Transcribe ───────────────────────────
    print("\n" + "="*40)
    print("STEP 1: TRANSCRIBING VIDEO")
    print("="*40)

    segments = transcribe_video(video_path, model_size=whisper_model)
    transcript = format_transcript(segments)

    if save_transcript_file:
        transcript_path = os.path.join(session_folder, "transcript.txt")
        save_transcript(segments, transcript_path)

    # ─── Step 2: AI Analysis ──────────────────────────
    print("\n" + "="*40)
    print("STEP 2: AI FINDING BEST MOMENTS")
    print("="*40)

    # Check if Ollama is available
    ollama_available = check_ollama()

    clips = find_best_moments(
        transcript,
        num_clips=num_clips,
        clip_duration=clip_duration
    )

    # Sort by virality score
    clips = score_clips(clips)

    # Print found clips
    print(f"\n🏆 Top {len(clips)} clips found:")
    for clip in clips:
        print(f"   #{clip['clip_number']} | Score: {clip.get('virality_score', 'N/A')} | {clip.get('title', 'Untitled')}")
        print(f"        ⏱️  {clip['start']}s → {clip['end']}s")

    # ─── Step 3: Cut Clips ────────────────────────────
    print("\n" + "="*40)
    print("STEP 3: CUTTING CLIPS")
    print("="*40)

    clips_folder = os.path.join(session_folder, "clips")
    successful, failed = cut_all_clips(
        video_path,
        clips,
        clips_folder,
        vertical=vertical
    )

    # ─── Step 4: Save Results ─────────────────────────
    results = {
        "video": os.path.basename(video_path),
        "duration": info['duration_str'],
        "total_clips": len(successful),
        "session_folder": session_folder,
        "clips": successful
    }

    results_path = os.path.join(session_folder, "results.json")
    with open(results_path, 'w') as f:
        json.dump(results, f, indent=2)

    # ─── Summary ──────────────────────────────────────
    print("\n" + "="*40)
    print("✅ DONE! SUMMARY")
    print("="*40)
    print(f"📹 Input video: {os.path.basename(video_path)}")
    print(f"🎬 Clips generated: {len(successful)}")
    print(f"📁 Output folder: {session_folder}")
    print(f"📄 Results saved: results.json")

    return results


# ─── Command Line Usage ───────────────────────────────
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='🎬 Local Video Clipper')
    parser.add_argument('video', help='Path to input video')
    parser.add_argument('--output', default='output_clips', help='Output folder')
    parser.add_argument('--clips', type=int, default=5, help='Number of clips')
    parser.add_argument('--duration', type=int, default=60, help='Clip duration in seconds')
    parser.add_argument('--model', default='large', help='Whisper model size')
    parser.add_argument('--vertical', action='store_true', help='Convert to vertical 9:16')

    args = parser.parse_args()

    run_clipper(
        video_path=args.video,
        output_folder=args.output,
        num_clips=args.clips,
        clip_duration=args.duration,
        whisper_model=args.model,
        vertical=args.vertical
    )
