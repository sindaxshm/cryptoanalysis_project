# cryptanalysis/crack_transposition.py

import itertools
from utils.common import clean_text
from utils.scoring import score_plaintext
from ciphers.transposition import transposition_decrypt

def permutation_to_keyword(perm: tuple) -> str:
    """
    Convert a permutation to a keyword that would produce that ordering.
    
    Example:
    - perm = (1, 3, 0, 2) means columns read in order: 1, 3, 0, 2
    - We need a keyword where:
      * Position 0 should be 3rd in alphabetical order (C)
      * Position 1 should be 1st in alphabetical order (A)
      * Position 2 should be 4th in alphabetical order (D)
      * Position 3 should be 2nd in alphabetical order (B)
    - Result: "CADB"
    """
    key_len = len(perm)
    # Create inverse mapping: what rank does each position have?
    ranks = [0] * key_len
    for rank, pos in enumerate(perm):
        ranks[pos] = rank
    
    # Convert ranks to letters (0='A', 1='B', etc.)
    keyword = ''.join(chr(65 + rank) for rank in ranks)
    return keyword

def try_permutation(ciphertext: str, num_cols: int, perm: tuple) -> tuple[str, str]:
    """
    Decrypt using a specific column permutation.
    Returns (plaintext, keyword) or ("", "") if failed.
    """
    keyword = permutation_to_keyword(perm)
    
    try:
        plaintext = transposition_decrypt(ciphertext, keyword)
        return plaintext, keyword
    except (ValueError, IndexError):
        return "", ""

def crack_transposition(ciphertext: str, min_key_len: int = 4, max_key_len: int = 8) -> dict:
    """
    Brute-force columnar transposition by trying all permutations for key lengths 4–8.
    Returns best plaintext, recovered keyword, score.
    """
    cleaned_ct = clean_text(ciphertext)
    best_score = float('inf')
    best_plaintext = ""
    best_keyword = ""
    best_key_length = 0
    
    print(f"[TRANSPOSITION] Cracking ciphertext of length {len(cleaned_ct)}...")
    
    for key_len in range(min_key_len, max_key_len + 1):
        total_perms = 1
        for i in range(1, key_len + 1):
            total_perms *= i
        
        print(f"  Testing key length {key_len} ({total_perms} permutations)...")
        
        tested = 0
        # All possible column orders
        for perm in itertools.permutations(range(key_len)):
            candidate, keyword = try_permutation(cleaned_ct, key_len, perm)
            if not candidate:
                continue
            
            tested += 1
            score = score_plaintext(candidate)
            
            if score < best_score:
                best_score = score
                best_plaintext = candidate
                best_keyword = keyword
                best_key_length = key_len
                print(f"    New best: key='{best_keyword}', score={best_score:.2f}, text={best_plaintext[:40]}...")
        
        print(f"    Tested {tested} valid permutations")
    
    return {
        "plaintext": best_plaintext,
        "key": best_keyword,
        "key_length": best_key_length,
        "score": best_score,
        "cipher": "Transposition"
    }


# ============== TEST ==============
if __name__ == "__main__":
    from ciphers.transposition import transposition_encrypt
    
    print("Testing Transposition Cracking...\n")
    
    plaintext = "WEAREDISCOVEREDFLEEATONCE"
    keyword = "ZEBRAS"
    
    print(f"Original : {plaintext}")
    print(f"Keyword  : {keyword}")
    
    ciphertext = transposition_encrypt(plaintext, keyword)
    print(f"Ciphertext: {ciphertext}\n")
    
    result = crack_transposition(ciphertext, min_key_len=4, max_key_len=8)
    
    print("\n--- CRACKING RESULT ---")
    print(f"Recovered key length: {result['key_length']}")
    print(f"Recovered key       : {result['key']}")
    print(f"Score               : {result['score']:.2f}")
    print(f"Plaintext           : {result['plaintext']}")
    print(f"Match               : {result['plaintext'] == plaintext}")
    
    # Verify the recovered key produces the same result
    if result['key']:
        verify = transposition_encrypt(plaintext, result['key'])
        print(f"\nVerification:")
        print(f"  Re-encrypt with recovered key: {verify}")
        print(f"  Matches original ciphertext  : {verify == ciphertext}")