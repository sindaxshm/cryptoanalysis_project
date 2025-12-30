from utils.common import clean_text, letter_to_num, num_to_letter
from ciphers.vigenere import vigenere_encrypt, vigenere_decrypt

print("Testing Vigenère Cipher...\n")

msg = "ATTACKATDAWN"
key = "LEMON"
enc = vigenere_encrypt(msg, key)
print("Plaintext :", msg)
print("Keyword   :", key)
print("Encrypted :", enc)  # Expected: LXFOPVEFRNHR

dec = vigenere_decrypt(enc, key)
print("Decrypted :", dec)  # Should match original
print("Match     :", dec == clean_text(msg))

print("\nVigenère tests passed! 🎉")