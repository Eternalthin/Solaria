import ffmpeg
import soundfile as sf
from .config import whisper_model

def extraer_audio(ruta_video, ruta_audio="audios/audio_extraido.mp3"):
    try:
        (
            ffmpeg
            .input(ruta_video)
            .output(ruta_audio, format='mp3', acodec='libmp3lame', ac=1, ar='16000')
            .run(overwrite_output=True, quiet=True)
        )
        print(f"Audio extraído en: {ruta_audio}")
        return ruta_audio
    except ffmpeg.Error as e:
        print(f"Error al extraer audio: {e.stderr.decode()}")
        return None

def extraer_texto_audio_whisper(ruta_audio):
    try:
        result = whisper_model.transcribe(ruta_audio, language="es")
        return result["text"]
    except Exception as e:
        print(f"Error al transcribir con Whisper: {e}")
        return ""
