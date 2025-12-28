from utils.common import clean_text, letter_to_num, num_to_letter, ALPHABET_SIZE

def modular_inverse(a: int, m: int = ALPHABET_SIZE) -> int:
    """
    Return modular inverse of a mod m if it exists.
    Raises ValueError if gcd(a, m) != 1.
    """
    for i in range(m):
        if (a * i) % m == 1:
            return i
    raise ValueError(f"No modular inverse for {a} mod {m} (gcd != 1)")

def affine_encrypt(plaintext: str, a: int, b: int) -> str:
    """
    Affine cipher: E(x) = (a*x + b) mod 26
    a must be coprime with 26 (gcd(a,26)==1)
    """
    if gcd := __import__('math').gcd(a, ALPHABET_SIZE) != 1:
        raise ValueError(f"Key 'a={a}' is invalid: must be coprime with 26 (gcd={gcd})")
    
    cleaned = clean_text(plaintext)
    ciphertext = []
    for letter in cleaned:
        x = letter_to_num(letter)
        encrypted_num = (a * x + b) % ALPHABET_SIZE
        ciphertext.append(num_to_letter(encrypted_num))
    return ''.join(ciphertext)

def affine_decrypt(ciphertext: str, a: int, b: int) -> str:
    """
    Decrypt: D(y) = a_inv * (y - b) mod 26
    """
    if __import__('math').gcd(a, ALPHABET_SIZE) != 1:
        raise ValueError(f"Key 'a={a}' is invalid for decryption")
    
    a_inv = modular_inverse(a)
    cleaned = clean_text(ciphertext)
    plaintext = []
    for letter in cleaned:
        y = letter_to_num(letter)
        decrypted_num = a_inv * (y - b) % ALPHABET_SIZE
        plaintext.append(num_to_letter(decrypted_num))
    return ''.join(plaintext)