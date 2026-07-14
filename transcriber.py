import whisper
import torch
import os

def get_device():
    """Check if GPU is available"""
    if torch.cuda.is_available():
        print("✅ Using GPU:", torch.cuda.get_device_name(0))
        return "cuda"
    else:
        print("⚠️ GPU not found, using CPU")
        return "cpu"

def transcribe_video(video_path, model_size="large"):
    """
    Transcribe video using Whisper
    Returns list of segments with timestamps
    """
    print(f"\n📝 Loading Whisper {model_size} model...")
    device = get_device()
    
    # Load whisper model
    model = whisper.load_model(model_size, device=device)
    
    print(f"🎵 Transcribing: {os.path.basename(video_path)}")
    print("⏳ Please wait...")
    
    # Transcribe
    result = model.transcribe(
        video_path,
        verbose=False,
        word_timestamps=True
    )
    
    segments = result["segments"]
    
    print(f"✅ Transcription complete! Found {len(segments)} segments")
    
    return segments

def format_transcript(segments):
    """
    Format segments into readable transcript
    """
    transcript = ""
    for seg in segments:
        start = seg['start']
        end = seg['end']
        text = seg['text'].strip()
        transcript += f"[{start:.1f}s - {end:.1f}s]: {text}\n"
    return transcript

def save_transcript(segments, output_path):
    """
    Save transcript to text file
    """
    transcript = format_transcript(segments)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(transcript)
    print(f"✅ Transcript saved: {output_path}")
    return transcript
