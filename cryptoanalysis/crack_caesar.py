from ciphers.caesar import caesar_decrypt
from utils.scoring import score_plaintext

def crack_caesar(ciphertext: str) -> dict:
    """
    Brute force all 25 shifts, return best plaintext with key and score.
    """
    best_score = float('inf')
    best_plaintext = ""
    best_key = 0
    
    cleaned_ct = ciphertext.upper()
    
    for shift in range(1, 26):  # Skip 0 (no shift)
        candidate = caesar_decrypt(cleaned_ct, shift)
        score = score_plaintext(candidate)
        
        if score < best_score:
            best_score = score
            best_plaintext = candidate
            best_key = shift
    
    return {
        "plaintext": best_plaintext,
        "key": best_key,
        "score": best_score,
        "cipher": "Caesar"
    }