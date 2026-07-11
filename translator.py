from deep_translator import GoogleTranslator


def translate_to_russian(text):
    """Переводит английское слово или фразу на русский без API-ключа."""
    return GoogleTranslator(source='en', target='ru').translate(text)
