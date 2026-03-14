bad_words = [
    "stupid",
    "idiot",
    "hate",
    "nonsense"
]


def contains_bad_word(text):

    text = text.lower()

    for word in bad_words:
        if word in text:
            return True

    return False