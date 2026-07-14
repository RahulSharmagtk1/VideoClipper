import yt_dlp
import os

def get_video_info_yt(url):
    """
    Get YouTube video info without downloading
    """
    ydl_opts = {'quiet': True, 'no_warnings': True}
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        
        duration = info.get('duration', 0)
        m, s = divmod(int(duration), 60)
        
        return {
            'title':       info.get('title', 'Unknown'),
            'channel':     info.get('uploader', 'Unknown'),
            'duration':    duration,
            'dur_str':     f"{m}m {s}s",
            'views':       info.get('view_count', 0),
            'thumbnail':   info.get('thumbnail', ''),
            'description': info.get('description', '')[:200],
        }

def download_youtube(url, output_folder="input_videos", quality="best"):
    """
    Download YouTube video locally
    Returns: local file path
    """
    os.makedirs(output_folder, exist_ok=True)

    ydl_opts = {
        'format':    'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl':   os.path.join(output_folder, '%(title)s.%(ext)s'),
        'quiet':     False,
        'merge_output_format': 'mp4',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info      = ydl.extract_info(url, download=True)
        filename  = ydl.prepare_filename(info)
        
        # Ensure .mp4 extension
        if not filename.endswith('.mp4'):
            filename = os.path.splitext(filename)[0] + '.mp4'
        
        return filename