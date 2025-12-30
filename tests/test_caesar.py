from ciphers.caesar import caesar_encrypt, caesar_decrypt

msg = "ATTACK AT DAWN"
encrypted = caesar_encrypt(msg, 3)
print("Encrypted (shift 3):", encrypted)  # Expected: DWWDFNDWGDZQ

decrypted = caesar_decrypt(encrypted, 3)
print("Decrypted:", decrypted)  # Expected: ATTACKATDAWN