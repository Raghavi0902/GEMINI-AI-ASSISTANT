from deep_translator import GoogleTranslator

def translate(text, language):

    return GoogleTranslator(
        source="auto",
        target=language
    ).translate(text)