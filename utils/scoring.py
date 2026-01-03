# utils/scoring.py

import math
from utils.common import clean_text, ALPHABET

# English letter frequencies (ETAOIN SRHD... ) - from Wikipedia/Cornell data
ENGLISH_FREQ = {
    'A': 8.167, 'B': 1.492, 'C': 2.782, 'D': 4.253, 'E': 12.702,
    'F': 2.228, 'G': 2.015, 'H': 6.094, 'I': 6.966, 'J': 0.153,
    'K': 0.772, 'L': 4.025, 'M': 2.406, 'N': 6.749, 'O': 7.507,
    'P': 1.929, 'Q': 0.095, 'R': 5.987, 'S': 6.327, 'T': 9.056,
    'U': 2.758, 'V': 0.978, 'W': 2.360, 'X': 0.150, 'Y': 1.974, 'Z': 0.074
}

def chi_squared_score(text: str) -> float:
    """
    Lower score = more English-like.
    Compares observed letter frequencies to English.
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

def score_plaintext(text: str) -> float:
    """
    Return a score where LOWER is better (we use chi-squared).
    You can invert it later if needed.
    """
    return chi_squared_score(text)