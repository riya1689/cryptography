def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    if mode == 'decrypt':
        shift = -shift
        
    for char in text:
        if char.isalpha():
            start = 65 if char.isupper() else 97
            # (Current char code - 'A' + shift) % 26 + 'A'
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

# --- User Input Section ---
text_input = input("Enter the text: ")
shift_input = int(input("Enter shift key (number): "))

# Encrypt
encrypted = caesar_cipher(text_input, shift_input, 'encrypt')
print(f"\nEncrypted: {encrypted}")

# Decrypt
decrypted = caesar_cipher(encrypted, shift_input, 'decrypt')
print(f"Decrypted: {decrypted}")