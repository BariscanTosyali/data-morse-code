from morse.mapping import MORSE

# Sözlüğü tersine çeviriyoruz: {".-": "A", "-...": "B", ...}
DECODE_DICT = {value: key for key, value in MORSE.items()}

def decode_word(morse_word):
    """
    Tek bir Morse kelimesini metne çevirir.
    """
    # Morse harflerini boşluktan ayırıp karşılıklarını buluyoruz
    letters = [DECODE_DICT[m_char] for m_char in morse_word.split() if m_char in DECODE_DICT]
    return "".join(letters)

def decode(morse_text):
    """
    Tüm Morse cümlesini metne çevirir. Kelimeler '|' ile ayrılmıştır.
    """
    # Önce kelimeleri ayırıyoruz
    morse_words = morse_text.split('|')
    # Her kelimeyi decode edip boşlukla birleştiriyoruz
    decoded_words = [decode_word(word) for word in morse_words]
    return " ".join(decoded_words)

if __name__ == "__main__":
    # Test: Önce encode et, sonra geri decode et (Round-trip)
    from morse.encoder import encode

    ORIGINAL = "HELLO WORLD"
    ENCODED = encode(ORIGINAL)
    DECODED = decode(ENCODED)

    print(f"Original: {ORIGINAL}")
    print(f"Morse:    {ENCODED}")
    print(f"Decoded:  {DECODED}")
