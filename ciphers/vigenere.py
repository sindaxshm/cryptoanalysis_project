from utils.common import clean_text, letter_to_num, num_to_letter, ALPHABET_SIZE

def vigenere_encrypt(plaintext: str, keyword: str) -> str:
    """
    Encrypt using Vigenère cipher with given keyword.
    Keyword is repeated to match plaintext length.
    """
    cleaned_plain = clean_text(plaintext)
    keyword_clean = clean_text(keyword)
    if not keyword_clean:
        raise ValueError("Keyword cannot be empty after cleaning")
    
    ciphertext = []
    key_index = 0
    for letter in cleaned_plain:
        shift = letter_to_num(keyword_clean[key_index % len(keyword_clean)])
        plain_num = letter_to_num(letter)
        encrypted_num = (plain_num + shift) % ALPHABET_SIZE
        ciphertext.append(num_to_letter(encrypted_num))
        key_index += 1
    
    return ''.join(ciphertext)

def vigenere_decrypt(ciphertext: str, keyword: str) -> str:
    """
    Decrypt Vigenère ciphertext with known keyword.
    """
    cleaned_cipher = clean_text(ciphertext)
    keyword_clean = clean_text(keyword)
    if not keyword_clean:
        raise ValueError("Keyword cannot be empty after cleaning")
    
    plaintext = []
    key_index = 0
    for letter in cleaned_cipher:
        shift = letter_to_num(keyword_clean[key_index % len(keyword_clean)])
        cipher_num = letter_to_num(letter)
        decrypted_num = (cipher_num - shift) % ALPHABET_SIZE
        plaintext.append(num_to_letter(decrypted_num))
        key_index += 1
    
    return ''.join(plaintext)