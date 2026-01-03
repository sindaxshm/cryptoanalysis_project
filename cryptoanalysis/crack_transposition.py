# cryptanalysis/crack_transposition.py

import itertools
from utils.common import clean_text
from utils.scoring import score_plaintext
from ciphers.transposition import transposition_decrypt  # We reuse decrypt logic

def try_permutation(ciphertext: str, num_cols: int, perm: tuple) -> str:
    """
    Decrypt using a specific column permutation (perm is tuple of column indices).
    Builds a fake keyword that produces this permutation.
    """
    # Create a fake keyword where letters are in order to produce the desired perm
    # e.g., perm = (2,0,1) → fake keyword with letters C A B
    fake_keyword_letters = sorted(range(num_cols), key=lambda i: perm[i])
    fake_keyword = ''.join(chr(65 + i) for i in fake_keyword_letters)  # A, B, C...
    
    try:
        plaintext = transposition_decrypt(ciphertext, fake_keyword)
        return plaintext
    except ValueError:
        return ""

def crack_transposition(ciphertext: str, min_key_len: int = 4, max_key_len: int = 8) -> dict:
    """
    Brute-force columnar transposition by trying all permutations for key lengths 4–8.
    Returns best plaintext, recovered keyword (approximate), score.
    """
    cleaned_ct = clean_text(ciphertext)
    best_score = float('inf')
    best_plaintext = ""
    best_keyword = ""
    best_key_length = 0
    
    for key_len in range(min_key_len, max_key_len + 1):
        # All possible column orders
        for perm in itertools.permutations(range(key_len)):
            candidate = try_permutation(cleaned_ct, key_len, perm)
            if not candidate:
                continue
                
            score = score_plaintext(candidate)
            
            if score < best_score:
                best_score = score
                best_plaintext = candidate
                # Recover a plausible keyword: use perm to build one
                ranks = sorted(range(key_len), key=lambda i: perm[i])
                best_keyword = ''.join(chr(65 + r) for r in ranks)  # e.g., "ACBD" if perm rearranges
                best_key_length = key_len
    
    return {
        "plaintext": best_plaintext,
        "key": best_keyword,
        "key_length": best_key_length,
        "score": best_score,
        "cipher": "Transposition"
    }