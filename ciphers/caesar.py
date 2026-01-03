from utils.common import clean_text, letter_to_num, num_to_letter, ALPHABET_SIZE
"""Very simple: each letter shifted by fixed amount.
We use clean_text() to preprocess.
Decryption reuses encryption logic with -shift."""

def caesar_encrypt(plaintext: str, shift: int) -> str:
    """
    Encrypt using Caesar cipher with given shift (key).
    Shift is modulo 26.
    """
    cleaned = clean_text(plaintext)
    shift = shift % ALPHABET_SIZE
    ciphertext = []
    for letter in cleaned:
        num = letter_to_num(letter)
        encrypted_num = (num + shift) % ALPHABET_SIZE
        ciphertext.append(num_to_letter(encrypted_num))
    return ''.join(ciphertext)

def caesar_decrypt(ciphertext: str, shift: int) -> str:
    """
    Decrypt Caesar ciphertext with known shift.
    """
    # Decryption is just encryption with negative shift
    return caesar_encrypt(ciphertext, -shift)