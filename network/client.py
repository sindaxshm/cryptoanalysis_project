# network/client.py

import socket

HOST = "127.0.0.1"
PORT = 65432

def intercept_message() -> tuple[str, str]:
    """
    Connect to server and receive intercepted ciphertext.
    Returns: (cipher_name, ciphertext)
    """
    print("[CLIENT] Connecting to server to intercept traffic...")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        data = s.recv(4096)  # Large enough for our messages
    
    if not data:
        raise ValueError("No data received")
    
    received = data.decode("utf-8")
    if "|" not in received:
        raise ValueError("Malformed data received")
    
    cipher_name, ciphertext = received.split("|", 1)
    
    print(f"[CLIENT] Interception successful!")
    print(f"[CLIENT] Detected cipher hint: {cipher_name} (but we'll ignore it for blind analysis later)")
    print(f"[CLIENT] Intercepted ciphertext: {ciphertext}\n")
    
    return cipher_name, ciphertext

if __name__ == "__main__":
    try:
        name, ct = intercept_message()
        print("You can now feed this ciphertext to the cryptanalysis module.")
    except Exception as e:
        print(f"[CLIENT] Error: {e}")
        print("Make sure the server is running first!")