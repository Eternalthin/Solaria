import librosa
import soundfile as sf

def cambiar_pitch(ruta_audio, semitonos, salida="audios/voz_modulada.wav"):
    """Cambia el tono de la voz (positivo = más aguda, negativo = más grave)."""
    y, sr = librosa.load(ruta_audio)
    y_mod = librosa.effects.pitch_shift(y, sr, n_steps=semitonos)
    sf.write(salida, y_mod, sr)
    return salida

def cambiar_velocidad(ruta_audio, factor, salida="audios/voz_rapida.wav"):
    """Cambia la velocidad (factor > 1 = más rápido, factor < 1 = más lento)."""
    y, sr = librosa.load(ruta_audio)
    y_mod = librosa.effects.time_stretch(y, factor)
    sf.write(salida, y_mod, sr)
    return salida
