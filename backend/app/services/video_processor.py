import os
import yt_dlp
import uuid

# Configuration - use absolute path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Check if FFmpeg is available
def is_ffmpeg_available():
    """Check if FFmpeg is installed and available."""
    import shutil
    return shutil.which('ffmpeg') is not None

def download_youtube_audio(youtube_url: str) -> str:
    """
    Downloads audio from a YouTube URL using yt-dlp.
    Returns the absolute path to the downloaded audio file.
    Works with or without FFmpeg - tries best option available.
    """
    unique_filename = f"youtube_{uuid.uuid4()}"
    output_template = os.path.join(UPLOAD_DIR, unique_filename)
    
    has_ffmpeg = is_ffmpeg_available()

    # If FFmpeg available, use it for MP3 conversion
    if has_ffmpeg:
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': output_template,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'quiet': False,
            'no_warnings': False,
        }
        extension = '.mp3'
    else:
        # Without FFmpeg, download best audio format directly (usually m4a or webm)
        print("⚠️ FFmpeg not found - downloading audio in original format")
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': output_template + '.%(ext)s',
            'quiet': False,
            'no_warnings': False,
        }
        extension = None  # Will be determined by yt-dlp

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading from YouTube: {youtube_url}")
            info = ydl.extract_info(youtube_url, download=True)
            
            # Find the downloaded file
            if extension:
                final_path = output_template + extension
            else:
                # Get actual extension from download
                ext = info.get('ext', 'm4a')
                final_path = f"{output_template}.{ext}"
            
            if os.path.exists(final_path):
                print(f"✅ Download successful: {final_path}")
                return os.path.abspath(final_path)
            else:
                # Try to find any file with the output template name
                import glob
                matches = glob.glob(f"{output_template}.*")
                if matches:
                    print(f"✅ Download successful: {matches[0]}")
                    return os.path.abspath(matches[0])
                raise Exception(f"File not found after download. Expected: {final_path}")
            
    except Exception as e:
        error_msg = str(e)
        print(f"❌ Error downloading YouTube video: {e}")
        raise Exception(f"YouTube download failed: {error_msg}")

def extract_audio_from_video(video_path: str) -> str:
    """
    Extracts audio from a video file.
    Requires FFmpeg - returns clear error if not available.
    """
    if not is_ffmpeg_available():
        raise Exception(
            "FFmpeg is required to process video files. "
            "Please either:\n"
            "1. Install FFmpeg (see INSTALL_FFMPEG.md), OR\n"
            "2. Upload an audio file instead (MP3, WAV, M4A)"
        )
    
    try:
        import ffmpeg
        
        base_name = os.path.splitext(video_path)[0]
        output_path = f"{base_name}.mp3"
        
        print(f"Extracting audio from: {video_path}")
        
        stream = ffmpeg.input(video_path)
        stream = ffmpeg.output(stream, output_path, acodec='libmp3lame', q=2, loglevel='error')
        ffmpeg.run(stream, overwrite_output=True)
        
        if os.path.exists(output_path):
            print(f"✅ Audio extraction successful: {output_path}")
            return os.path.abspath(output_path)
        else:
            raise Exception("Audio file not created after extraction")
    except ImportError:
        raise Exception("ffmpeg-python package not installed")
    except Exception as e:
        print(f"❌ Error extracting audio: {e}")
        raise Exception(f"Audio extraction failed: {str(e)}")
