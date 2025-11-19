import os
from functions.pdf_tools import leer_pdf
from functions.audio_tools import extraer_audio, extraer_texto_audio_whisper
from functions.chat_tools import chat_qwen
from functions.config import messages
from functions.Voice_modulation.audio_mod import cambiar_pitch, cambiar_velocidad


print("Chat iniciado. Escribe 'salir' para terminar.")
print("Comandos disponibles:")
print("  /pdf nombre.pdf          → Cargar y leer un PDF")
print("  /video nombre.mp4        → Extraer audio de un video")
print("  /transcribir nombre.mp3  → Transcribir un archivo de audio con Whisper\n")
print("  /voz nombre.wav          → Modificar tono y velocidad de un archivo de audio\n")


while True:
    user_input = input("Tú: ")
    if user_input.lower() == "salir":
        print("Fin del chat.")
        break

    # PDF
    if user_input.startswith("/pdf "):
        archivo = user_input.split(" ", 1)[1]

        if os.path.exists(f"pdfs/{archivo}"):
            contenido_pdf = leer_pdf(f"pdfs/{archivo}")
            if len(contenido_pdf) > 5000:
                contenido_pdf = contenido_pdf[:5000] + "\n... (contenido recortado)"
            
            messages.append({
                "role": "system", 
                "content": f"Se ha cargado el PDF '{archivo}'. Aquí tienes su contenido para que lo uses en la conversación:\n{contenido_pdf}"
            })
            print(f"✅ PDF '{archivo}' cargado correctamente.\n")
        else:
            print("⚠️ Archivo PDF no encontrado.\n")
        continue

    # Video
    if user_input.startswith("/video "):
        archivo = user_input.split(" ", 1)[1]
        if os.path.exists(f"videos/{archivo}"):
            extraer_audio(f"videos/{archivo}")
        else:
            print("⚠️ Archivo de video no encontrado.\n")
        continue

    # Transcripción
    if user_input.startswith("/transcribir "):
        archivo = user_input.split(" ", 1)[1]
        if os.path.exists(f"audios/{archivo}"):
            texto = extraer_texto_audio_whisper(f"audios/{archivo}")
            print(f"📝 Transcripción:\n{texto}\n")
            messages.append({"role": "system", "content": f"Transcripción de '{archivo}': {texto}"})
        else:
            print("⚠️ Archivo de audio no encontrado.\n")
        continue
    
    # Voice modulation
    if user_input.startswith("/voz "):
        archivo = user_input.split(" ", 1)[1]
        if os.path.exists(f"audios/{archivo}"):
            try:
                # Pedir al usuario los valores
                semitonos = int(input("Ingresa los semitonos (+ agudo, - grave, ej: 5 o -5): "))
                velocidad = float(input("Ingresa el factor de velocidad (1 = normal, 0.5 = lento, 2 = rápido): "))

                # Aplicar cambios
                salida_pitch = cambiar_pitch(f"audios/{archivo}", semitonos, "audios/voz_modulada_pitch.wav")
                salida_final = cambiar_velocidad(salida_pitch, velocidad, "audios/voz_modulada_final.wav")

                print(f"🎵 Voz modulada guardada en: {salida_final}\n")

            except Exception as e:
                print(f"⚠️ Error en la modulación: {e}")

        else:
            print("⚠️ Archivo de audio no encontrado.\n")
        continue

    # Chat normal
    chat_qwen(user_input)