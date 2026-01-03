# tests/test_full_detection.py

from network.client import intercept_message
from cryptoanalysis.detect_and_crack import detect_and_crack

print("=== FULL END-TO-END DEMO SIMULATION ===\n")

# Option 1: Manual ciphertext
# ciphertext = "LXFOPVEFRNHR"  # Vigenère example

# Option 2: Real interception simulation
try:
    print("Step 1: Starting server in background... (run manually if needed)\n")
    # In real demo, run server separately first
    _, ciphertext = "Vigenère", "LLGHYBUODISPFJQONNETUFZXJXJVPTRCFFKMZMUZWTKIEIIMEIUJEZWXQSIVJEEBIWSYVFQTLMERPEQ"  # Simulate
    print("Intercepted ciphertext:", ciphertext, "\n")
except:
    ciphertext = input("Paste intercepted ciphertext: ")

# Run full analysis
result = detect_and_crack(ciphertext)

print("\nCryptanalysis complete!")