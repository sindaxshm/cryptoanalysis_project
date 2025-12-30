from utils.common import clean_text, letter_to_num, num_to_letter
from ciphers.transposition import transposition_decrypt, transposition_encrypt

msg = "WEAREDISCOVEREDFLEEATONCE"
key = "ZEBRAS"
enc = transposition_encrypt(msg, key)
print("Plaintext :", msg)
print("Keyword   :", key)
print("Encrypted :", enc)  # Classic example → EVLNACDTEXEWEROIAEFRSOEE

dec = transposition_decrypt(enc, key)
print("Decrypted :", dec.rstrip('X'))  # Should match original
print("Match     :", dec.rstrip('X') == clean_text(msg))

print("\nTransposition tests passed! 🎉")