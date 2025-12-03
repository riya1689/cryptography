import numpy as np

def hill_cipher(text, key_matrix):
    n = len(key_matrix)
    # Pad text with 'X' if length is not even
    if len(text) % n != 0:
        text += 'X' * (n - len(text) % n)
    
    text_vector = [ord(char) - 65 for char in text.upper() if char.isalpha()]
    cipher_text = ""
    
    for i in range(0, len(text_vector), n):
        vec = np.array(text_vector[i:i+n])
        res = np.dot(key_matrix, vec) % 26
        cipher_text += "".join([chr(num + 65) for num in res])
        
    return cipher_text

# --- User Input Section ---
print("Enter 2x2 Key Matrix (Use invertible numbers like: Row1=3 3, Row2=2 5)")
r1 = list(map(int, input("Enter Row 1 (two numbers space separated): ").split()))
r2 = list(map(int, input("Enter Row 2 (two numbers space separated): ").split()))

key = np.array([r1, r2])

text_input = input("Enter text to encrypt: ")

print(f"\nOriginal: {text_input}")
print(f"Encrypted: {hill_cipher(text_input, key)}")