# tests/test_common.py
from utils.common import clean_text, letter_to_num, num_to_letter

text = "Hello, World! 123"
print("Cleaned:", clean_text(text))  # Expected: HELLOWORLD

print(letter_to_num('A'))  # 0
print(letter_to_num('Z'))  # 25
print(num_to_letter(0))    # A
print(num_to_letter(25))   # Z
print(num_to_letter(26))   # A (mod 26)