from cryptoanalysis.crack_caesar import crack_caesar
from cryptoanalysis.crack_affine import crack_affine
from cryptoanalysis.crack_vigenere import crack_vigenere
from cryptoanalysis.crack_transposition import crack_transposition
from utils.scoring import score_plaintext

def detect_and_crack(ciphertext: str) -> dict:
    """
    Run all four crackers and return the best result.
    Lower score = better (chi-squared).
    """
    print("[ANALYSIS] Running automatic cryptanalysis on intercepted ciphertext...\n")
    
    results = []
    
    print("Trying Caesar...")
    caesar_result = crack_caesar(ciphertext)
    results.append(caesar_result)
    print(f"  → Score: {caesar_result['score']:.2f}")
    
    print("Trying Affine...")
    affine_result = crack_affine(ciphertext)
    results.append(affine_result)
    print(f"  → Score: {affine_result['score']:.2f}")
    
    print("Trying Vigenère...")
    vigenere_result = crack_vigenere(ciphertext)
    results.append(vigenere_result)
    print(f"  → Score: {vigenere_result['score']:.2f} | Key length: {vigenere_result['key_length']}")
    
    print("Trying Transposition...")
    transp_result = crack_transposition(ciphertext, min_key_len=4, max_key_len=7)
    results.append(transp_result)
    print(f"  → Score: {transp_result['score']:.2f} | Key length: {transp_result['key_length']}")
    
    # Sort by score (lower = better)
    results.sort(key=lambda r: r['score'])
    
    best = results[0]
    second_best_score = results[1]['score'] if len(results) > 1 else float('inf')
    
    # Confidence: how much better is the best?
    if second_best_score > best['score']:
        confidence = "High" if (second_best_score - best['score']) > 20 else "Medium"
    else:
        confidence = "Low"
    
    print("\n" + "="*60)
    print("AUTOMATIC CRYPTANALYSIS RESULT")
    print("="*60)
    print(f"Most likely cipher   : {best['cipher']}")
    print(f"Confidence           : {confidence}")
    print(f"Recovered key        : {best.get('key', 'N/A')} (length: {best.get('key_length', 'N/A')})")
    print(f"Score                : {best['score']:.2f}")
    print(f"Recovered plaintext  :\n{best['plaintext']}")
    print("="*60)
    
    # Add confidence to result
    best["confidence"] = confidence
    best["all_results"] = results  # Optional: for debugging
    
    return best