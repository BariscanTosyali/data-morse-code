from morse.mapping import MORSE

def encode_word(word):
    """
    Bir kelimeyi Morse koduna çevirir. Harfler arası boşluk bırakır.
    """
    # Harfleri büyük harfe çevirip karşılığını alıyoruz, geçersiz karakterleri atlıyoruz.
    morse_letters = [MORSE[char.upper()] for char in word if char.upper() in MORSE]
    return " ".join(morse_letters)

def encode(text):
    """
    Tüm metni Morse koduna çevirir. Kelimeler arası '|' bırakır.
    """
    # Metni kelimelere bölüyoruz
    words = text.split()
    # Her kelimeyi encode_word ile çevirip aralarına '|' ekliyoruz
    encoded_words = [encode_word(word) for word in words]
    return "|".join(encoded_words)

if __name__ == "__main__":
    # Örnek kullanım
    EXAMPLE_WORD = "abc"
    ENCODED_WORD = encode_word(EXAMPLE_WORD)
    print(f"Encoded word '{EXAMPLE_WORD}' to Morse code: '{ENCODED_WORD}'")

    EXAMPLE_SENTENCE = "Hi Guys"
    ENCODED_SENTENCE = encode(EXAMPLE_SENTENCE)
    print(f"Encoded '{EXAMPLE_SENTENCE}' to Morse code: '{ENCODED_SENTENCE}'")
