import math
from utils.common import clean_text, ALPHABET

# English letter frequencies (for Caesar, Affine, Transposition)
ENGLISH_FREQ = {
    'A': 8.167, 'B': 1.492, 'C': 2.782, 'D': 4.253, 'E': 12.702,
    'F': 2.228, 'G': 2.015, 'H': 6.094, 'I': 6.966, 'J': 0.153,
    'K': 0.772, 'L': 4.025, 'M': 2.406, 'N': 6.749, 'O': 7.507,
    'P': 1.929, 'Q': 0.095, 'R': 5.987, 'S': 6.327, 'T': 9.056,
    'U': 2.758, 'V': 0.978, 'W': 2.360, 'X': 0.150, 'Y': 1.974, 'Z': 0.074
}

def chi_squared_score(text: str) -> float:
    """
    Lower score = more English-like (used for Caesar, Affine, Transposition)
    """
    cleaned = clean_text(text)
    if len(cleaned) == 0:
        return float('inf')
    
    observed = {letter: 0 for letter in ALPHABET}
    for letter in cleaned:
        observed[letter] += 1
    
    total = len(cleaned)
    chi2 = 0.0
    for letter in ALPHABET:
        expected_count = (ENGLISH_FREQ[letter] / 100.0) * total
        observed_count = observed[letter]
        if expected_count > 0:
            chi2 += (observed_count - expected_count) ** 2 / expected_count
    
    return chi2

# Bigram log frequencies (higher = more common) - for Playfair
# Source: practicalcryptography.com & Peter Norvig's corpus
BIGRAM_LOG_FREQ = {
    'TH': 9.45, 'HE': 8.92, 'IN': 8.37, 'ER': 8.10, 'AN': 7.91,
    'RE': 7.81, 'ND': 7.59, 'AT': 7.48, 'ON': 7.43, 'NT': 7.36,
    'EN': 7.34, 'ES': 7.30, 'TE': 7.26, 'ED': 7.24, 'OR': 7.22,
    'TI': 7.20, 'IS': 7.18, 'IT': 7.16, 'ST': 7.14, 'AR': 7.12,
    'TO': 7.10, 'AL': 7.08, 'HA': 7.06, 'ET': 7.04, 'NG': 7.02,
    'SE': 7.00, 'OU': 6.98, 'AS': 6.96, 'VE': 6.94, 'HI': 6.92,
    'OF': 6.90, 'LE': 6.88, 'RI': 6.86, 'RO': 6.84, 'IC': 6.82,
    # Add more if you want — this top 35 is excellent
}
FLOOR = -20.0  # Stronger penalty
def bigram_score(text: str) -> float:
    """
    Bigram log probability score.
    Higher score = more English-like (used for Playfair)
    """
    cleaned = clean_text(text)
    if len(cleaned) < 2:
        return FLOOR * 10
    
    score = 0.0
    for i in range(len(cleaned) - 1):
        bigram = cleaned[i:i+2]
        score += BIGRAM_LOG_FREQ.get(bigram, FLOOR)
    
    return score

def score_plaintext(text: str, use_bigrams: bool = False) -> float:
    """
    Unified scoring function.
    - use_bigrams=False (default): chi-squared → lower better (Caesar, Affine, Transposition)
    - use_bigrams=True: bigram score → higher better (Playfair)
    """
    if use_bigrams:
        return bigram_score(text)
    else:
        return chi_squared_score(text)