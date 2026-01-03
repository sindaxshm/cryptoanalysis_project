from ciphers.affine import affine_decrypt
from utils.scoring import score_plaintext
import math

VALID_A = [1,3,5,7,9,11,15,17,19,21,23,25]  # Coprime with 26

def crack_affine(ciphertext: str) -> dict:
    best_score = float('inf')
    best_plaintext = ""
    best_a = 0
    best_b = 0
    
    cleaned_ct = ciphertext.upper()
    
    for a in VALID_A:
        for b in range(26):
            try:
                candidate = affine_decrypt(cleaned_ct, a, b)
                score = score_plaintext(candidate)
                
                if score < best_score:
                    best_score = score
                    best_plaintext = candidate
                    best_a = a
                    best_b = b
            except ValueError:
                continue  # Invalid key (shouldn't happen with VALID_A)
    
    return {
        "plaintext": best_plaintext,
        "key": (best_a, best_b),
        "score": best_score,
        "cipher": "Affine"
    }