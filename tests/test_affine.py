from ciphers.affine import affine_encrypt, affine_decrypt

msg = "AFFINE CIPHER"
enc = affine_encrypt(msg, a=5, b=8)
print("Encrypted (a=5,b=8):", enc)  # Expected: ILIHWUMXKRWUB

dec = affine_decrypt(enc, a=5, b=8)
print("Decrypted:", dec)  # Should match original