"""Translate words in five languages to English."""

WORD_TRANSLATIONS = {
    "hello": {
        "English": "hello",
        "Spanish": "hola",
        "French": "bonjour",
        "German": "hallo",
        "Italian": "ciao",
    },
    "goodbye": {
        "English": "goodbye",
        "Spanish": "adiós",
        "French": "au revoir",
        "German": "auf wiedersehen",
        "Italian": "arrivederci",
    },
    "please": {
        "English": "please",
        "Spanish": "por favor",
        "French": "s'il vous plaît",
        "German": "bitte",
        "Italian": "per favore",
    },
    "thank you": {
        "English": "thank you",
        "Spanish": "gracias",
        "French": "merci",
        "German": "danke",
        "Italian": "grazie",
    },
    "yes": {
        "English": "yes",
        "Spanish": "sí",
        "French": "oui",
        "German": "ja",
        "Italian": "sì",
    },
    "no": {
        "English": "no",
        "Spanish": "no",
        "French": "non",
        "German": "nein",
        "Italian": "no",
    },
    "water": {
        "English": "water",
        "Spanish": "agua",
        "French": "eau",
        "German": "wasser",
        "Italian": "acqua",
    },
    "food": {
        "English": "food",
        "Spanish": "comida",
        "French": "nourriture",
        "German": "essen",
        "Italian": "cibo",
    },
    "house": {
        "English": "house",
        "Spanish": "casa",
        "French": "maison",
        "German": "haus",
        "Italian": "casa",
    },
    "book": {
        "English": "book",
        "Spanish": "libro",
        "French": "livre",
        "German": "buch",
        "Italian": "libro",
    },
    "friend": {
        "English": "friend",
        "Spanish": "amigo",
        "French": "ami",
        "German": "freund",
        "Italian": "amico",
    },
    "family": {
        "English": "family",
        "Spanish": "familia",
        "French": "famille",
        "German": "familie",
        "Italian": "famiglia",
    },
    "school": {
        "English": "school",
        "Spanish": "escuela",
        "French": "école",
        "German": "schule",
        "Italian": "scuola",
    },
    "sun": {
        "English": "sun",
        "Spanish": "sol",
        "French": "soleil",
        "German": "sonne",
        "Italian": "sole",
    },
    "moon": {
        "English": "moon",
        "Spanish": "luna",
        "French": "lune",
        "German": "mond",
        "Italian": "luna",
    },
    "dog": {
        "English": "dog",
        "Spanish": "perro",
        "French": "chien",
        "German": "hund",
        "Italian": "cane",
    },
    "cat": {
        "English": "cat",
        "Spanish": "gato",
        "French": "chat",
        "German": "katze",
        "Italian": "gatto",
    },
    "apple": {
        "English": "apple",
        "Spanish": "manzana",
        "French": "pomme",
        "German": "apfel",
        "Italian": "mela",
    },
    "bread": {
        "English": "bread",
        "Spanish": "pan",
        "French": "pain",
        "German": "brot",
        "Italian": "pane",
    },
    "milk": {
        "English": "milk",
        "Spanish": "leche",
        "French": "lait",
        "German": "milch",
        "Italian": "latte",
    },
}

TRANSLATIONS_TO_ENGLISH = {
    language: {
        translations[language].casefold(): english
        for english, translations in WORD_TRANSLATIONS.items()
    }
    for language in ("English", "Spanish", "French", "German", "Italian")
}


def translate_to_english(word, language):
    """Return the English equivalent of a word in the chosen language."""
    if language not in TRANSLATIONS_TO_ENGLISH:
        raise ValueError(f"Unsupported language: {language}")
    return TRANSLATIONS_TO_ENGLISH[language].get(word.strip().casefold())


if __name__ == "__main__":
    print("Translate a word to English (enter 'q' to quit).")
    print("Languages: English, Spanish, French, German, Italian")

    while True:
        language = input("Enter the word's language: ").strip().title()
        if language.casefold() == "q":
            break
        if language not in TRANSLATIONS_TO_ENGLISH:
            print("Please choose one of the listed languages.")
            continue

        word = input("Enter a word: ").strip()
        if word.casefold() == "q":
            break

        translation = translate_to_english(word, language)
        if translation is None:
            print("Word not found in the dictionary.")
        else:
            print(f"English: {translation}")
