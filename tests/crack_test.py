# quick_crack_test.py

from ciphers.caesar import caesar_encrypt
from cryptoanalysis.crack_caesar import crack_caesar

from ciphers.affine import affine_encrypt
from cryptoanalysis.crack_affine import crack_affine

from utils.common import clean_text

msg = "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG THIS IS A SECRET MESSAGE"

print("Texte original :", msg)
print()

# Test César
shift = 7
ct_caesar = caesar_encrypt(msg, shift)
print("César - Ciphertext :", ct_caesar)
result_caesar = crack_caesar(ct_caesar)
print("César - Plaintext récupéré :", result_caesar["plaintext"])
print("César - Clé trouvée :", result_caesar["key"])
print("César - Match :", clean_text(result_caesar["plaintext"]) == clean_text(msg))
print()

# Test Affine
a, b = 5, 8  # a=5 est coprime avec 26
ct_affine = affine_encrypt(msg, a, b)
print("Affine - Ciphertext :", ct_affine)
result_affine = crack_affine(ct_affine)
print("Affine - Plaintext récupéré :", result_affine["plaintext"])
print("Affine - Clé trouvée :", result_affine["key"])
print("Affine - Match :", clean_text(result_affine["plaintext"]) == clean_text(msg))