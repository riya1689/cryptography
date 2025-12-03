def generate_matrix(key):
    key = key.upper().replace("J", "I") + "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    matrix = []
    seen = set()
    for char in key:
        if char not in seen and char.isalpha():
            matrix.append(char)
            seen.add(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_pos(matrix, char):
    for r, row in enumerate(matrix):
        if char in row:
            return r, row.index(char)

def playfair_encrypt(text, key):
    matrix = generate_matrix(key)
    text = text.upper().replace("J", "I").replace(" ", "")
    
    # Simple padding logic
    if len(text) % 2 != 0: 
        text += 'X'
    
    cipher = ""
    for i in range(0, len(text), 2):
        r1, c1 = find_pos(matrix, text[i])
        r2, c2 = find_pos(matrix, text[i+1])
        
        if r1 == r2: # Same Row
            cipher += matrix[r1][(c1+1)%5] + matrix[r2][(c2+1)%5]
        elif c1 == c2: # Same Col
            cipher += matrix[(r1+1)%5][c1] + matrix[(r2+1)%5][c2]
        else: # Rectangle
            cipher += matrix[r1][c2] + matrix[r2][c1]
            
    return cipher

# --- User Input Section ---
text_input = input("Enter Text to Encrypt: ")
key_input = input("Enter Keyword: ")


print(f"\nPlayfair Encrypted: {playfair_encrypt(text_input, key_input)}")