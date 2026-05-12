from langdetect import detect
from deep_translator import GoogleTranslator

def process_text(text: str):
    try:
        lang = detect(text)
    except:
        lang = "unknown"

    try:
        translated = GoogleTranslator(source='auto', target='en').translate(text)
    except:
        translated = text  # fallback if translation fails

    return {
        "original": text,
        "language": lang,
        "translated": translated
    }
