import requests
import json
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

def check_ollama():
    """Check if Ollama is running"""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama is running")
            return True
    except:
        print("❌ Ollama is not running!")
        print("👉 Please start Ollama from system tray")
        return False

def find_best_moments(transcript, num_clips=5, clip_duration=60):
    """
    Use Ollama AI to find the most engaging moments
    Returns list of clips with start/end times
    """
    print(f"\n🤖 AI analyzing transcript...")
    print(f"🎯 Finding top {num_clips} clips (~{clip_duration}s each)...")

    prompt = f"""You are a viral video editor. Analyze this video transcript and find the {num_clips} most engaging, interesting, or valuable moments.

TRANSCRIPT:
{transcript}

Rules:
- Each clip should be around {clip_duration} seconds long
- Pick moments that are complete thoughts or stories
- Focus on: interesting facts, emotional moments, funny parts, key insights
- Make sure start and end times exist in the transcript

Return ONLY a JSON array, no other text:
[
  {{
    "clip_number": 1,
    "start": 10.5,
    "end": 70.5,
    "title": "Short catchy title",
    "reason": "Why this is engaging",
    "virality_score": 85
  }}
]"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.3,
                    "num_predict": 1000
                }
            },
            timeout=120
        )

        result = response.json()["response"]

        # Extract JSON from response
        json_match = re.search(r'\[.*\]', result, re.DOTALL)
        if json_match:
            clips = json.loads(json_match.group())
            print(f"✅ AI found {len(clips)} best moments!")
            return clips
        else:
            print("⚠️ Could not parse AI response, using fallback method")
            return fallback_clips(transcript, num_clips, clip_duration)

    except Exception as e:
        print(f"⚠️ Ollama error: {e}")
        print("🔄 Using fallback method...")
        return fallback_clips(transcript, num_clips, clip_duration)

def fallback_clips(transcript, num_clips=5, clip_duration=60):
    """
    Fallback: Split video into equal parts if AI fails
    """
    print("🔄 Using equal split method...")

    lines = transcript.strip().split('\n')
    segments = []

    for line in lines:
        match = re.search(r'\[(\d+\.?\d*)s - (\d+\.?\d*)s\]', line)
        if match:
            segments.append({
                'start': float(match.group(1)),
                'end': float(match.group(2))
            })

    if not segments:
        return []

    total_duration = segments[-1]['end']
    interval = total_duration / num_clips
    clips = []

    for i in range(num_clips):
        start = i * interval
        end = min(start + clip_duration, total_duration)
        clips.append({
            "clip_number": i + 1,
            "start": round(start, 1),
            "end": round(end, 1),
            "title": f"Clip {i + 1}",
            "reason": "Auto-generated clip",
            "virality_score": 50
        })

    return clips

def score_clips(clips):
    """
    Sort clips by virality score
    """
    return sorted(clips, key=lambda x: x.get('virality_score', 0), reverse=True)
