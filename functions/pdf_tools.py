from PyPDF2 import PdfReader

def leer_pdf(ruta_pdf):
    texto = ""
    try:
        reader = PdfReader(ruta_pdf)
        for page in reader.pages:
            contenido = page.extract_text()
            if contenido:
                texto += contenido + "\n"
    except Exception as e:
        texto = f"Error al leer PDF: {e}"
    return texto.strip()
