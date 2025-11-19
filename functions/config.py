import whisper
from openai import OpenAI

# Cliente para Qwen (Chat)
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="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"
)

# Modelo Whisper local
whisper_model = whisper.load_model("base")

# Mensajes iniciales
messages = [
    {
        "role": "system",
        "content": (
            "Eres un asistente multifuncional que puede:\n"
            "1. Leer y analizar PDFs.\n"
            "2. Extraer audio de videos.\n"
            "3. Transcribir audio con Whisper.\n"
            "4. Mantener contexto de la conversación.\n"
        )
    }
]
