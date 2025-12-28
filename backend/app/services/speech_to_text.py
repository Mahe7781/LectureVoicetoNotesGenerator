import whisper

def transcribe_audio(file_path: str):
    # Whisper transcription logic
    model = whisper.load_model("base")
    # Transcribe with task="translate" to ensure output is in English
    result = model.transcribe(file_path, task="translate")
    return result["text"]
