import string

ALPHABET = string.ascii_uppercase  # 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
ALPHABET_SIZE = 26
#Standardizes input — removes spaces, punctuation, lowercase → uppercase. All our ciphers work on A-Z only.
def clean_text(text: str) -> str:
    """
    Remove non-alphabetic characters and convert to uppercase.
    Keeps only A-Z letters.
    """
    return ''.join(c.upper() for c in text if c.isalpha())
#Number-letter conversions: Essential for modular arithmetic.
def letter_to_num(letter: str) -> int:
    """Convert letter (A-Z) to number 0-25"""
    return ALPHABET.index(letter)

def num_to_letter(num: int) -> str:
    """Convert number 0-25 to letter A-Z (mod 26)"""
    return ALPHABET[num % ALPHABET_SIZE]