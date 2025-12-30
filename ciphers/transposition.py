from utils.common import clean_text

def transposition_encrypt(plaintext: str, keyword: str) -> str:
    """
    Simple columnar transposition.
    Columns are ordered by alphabetical order of keyword letters (A=1, B=2, ...).
    Ties broken by left-to-right position.
    """
    cleaned = clean_text(plaintext)
    keyword_clean = clean_text(keyword)
    if not keyword_clean:
        raise ValueError("Keyword cannot be empty")
    
    # Create column order: sort by letter, keep original index for ties
    col_order = sorted(
        range(len(keyword_clean)),
        key=lambda i: keyword_clean[i]
    )
    
    # Number of rows needed
    num_cols = len(keyword_clean)
    num_rows = (len(cleaned) + num_cols - 1) // num_cols  # Ceiling division
    
    # Pad with 'X' if needed (common in classical crypto)
    padded = cleaned.ljust(num_rows * num_cols, 'X')
    
    # Build grid: row-major write
    grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
    for i, letter in enumerate(padded):
        row, col = divmod(i, num_cols)
        grid[row][col] = letter
    
    # Read in column order
    ciphertext = []
    for col_idx in col_order:
        for row in range(num_rows):
            ciphertext.append(grid[row][col_idx])
    
    return ''.join(ciphertext)

def transposition_decrypt(ciphertext: str, keyword: str) -> str:
    """
    Decrypt columnar transposition.
    """
    cleaned = clean_text(ciphertext)  # Remove any non-alpha if needed
    keyword_clean = clean_text(keyword)
    if not keyword_clean:
        raise ValueError("Keyword cannot be empty")
    
    num_cols = len(keyword_clean)
    num_rows = (len(cleaned) + num_cols - 1) // num_cols
    
    # Expected full length (including padding)
    full_len = num_rows * num_cols
    if len(cleaned) < full_len:
        raise ValueError("Ciphertext too short for given key")
    
    col_order = sorted(
        range(num_cols),
        key=lambda i: keyword_clean[i]
    )
    
    # Reverse mapping: where each column goes in output
    write_order = [0] * num_cols
    for new_pos, orig_col in enumerate(col_order):
        write_order[orig_col] = new_pos
    
    # Build grid for writing
    grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
    
    # Fill grid by reading ciphertext in col_order
    pos = 0
    for col_idx in col_order:
        for row in range(num_rows):
            if pos < len(cleaned):
                grid[row][col_idx] = cleaned[pos]
                pos += 1
    
    # Read row-major
    plaintext = []
    for row in range(num_rows):
        for col in range(num_cols):
            plaintext.append(grid[row][col])
    
    result = ''.join(plaintext)
    # Remove common padding 'X' at end
    return result.rstrip('X')