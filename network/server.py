# network/server.py

# IMPORTANT: Run this module from the project root using:
# python -m network.server
# NOT: python network/server.py

import socket
import random
from ciphers.caesar import caesar_encrypt
from ciphers.affine import affine_encrypt
from ciphers.vigenere import vigenere_encrypt
from ciphers.transposition import transposition_encrypt

# List of available ciphers with their encrypt functions and example keys
CIPHERS = [
    {"name": "Caesar",       "encrypt": caesar_encrypt,       "key_gen": lambda: random.randint(1, 25)},
    {"name": "Affine",       "encrypt": affine_encrypt,       "key_gen": lambda: (random.choice([1,3,5,7,9,11,15,17,19,21,23,25]), random.randint(0, 25))},
    {"name": "Vigenère",     "encrypt": vigenere_encrypt,     "key_gen": lambda: "SECRETKEY"},  # Fixed for demo consistency, or randomize
    {"name": "Transposition","encrypt": transposition_encrypt,"key_gen": lambda: "ZEBRAS"},
]

HOST = "127.0.0.1"  # localhost
PORT = 65432       # arbitrary non-privileged port

def load_message() -> str:
    """Load a sample plaintext message"""
    try:
        with open("data/sample.txt", "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG. THIS IS A SECRET MESSAGE SENT OVER THE NETWORK."

def start_server():
    message = load_message()
    
    # Randomly select a cipher
    chosen = random.choice(CIPHERS)
    name = chosen["name"]
    encrypt_func = chosen["encrypt"]
    key = chosen["key_gen"]()
    
    # Generate ciphertext
    if name == "Affine":
        a, b = key
        ciphertext = encrypt_func(message, a, b)
        key_str = f"a={a}, b={b}"
    else:
        ciphertext = encrypt_func(message, key)
        key_str = str(key)
    
    print(f"[SERVER] Using cipher: {name}")
    print(f"[SERVER] Key: {key_str}")
    print(f"[SERVER] Plaintext: {message[:80]}...")
    print(f"[SERVER] Ciphertext: {ciphertext}")
    print(f"[SERVER] Waiting for client on {HOST}:{PORT}...\n")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Client connected: {addr}")
            # Send cipher name and ciphertext (simple format: NAME|CIPHERTEXT)
            data = f"{name}|{ciphertext}".encode("utf-8")
            conn.sendall(data)
            print("[SERVER] Ciphertext sent. Closing connection.")

if __name__ == "__main__":
    start_server()