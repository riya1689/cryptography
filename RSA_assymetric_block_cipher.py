def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def rsa_algo(p, q, msg):
    n = p * q
    phi = (p - 1) * (q - 1)
    
    # Find e
    e = 2
    while e < phi:
        if gcd(e, phi) == 1: break
        e += 1
        
    # Find d (modular inverse)
    k = 1
    while (k * phi + 1) % e != 0:
        k += 1
    d = (k * phi + 1) // e
    
    print(f"\nCalculated Public Key: ({e}, {n})")
    print(f"Calculated Private Key: ({d}, {n})")
    
    # Encrypt & Decrypt
    c = (msg ** e) % n
    m = (c ** d) % n
    return c, m

# --- User Input Section ---
try:
    p_in = int(input("Enter Prime number p (e.g., 3): "))
    q_in = int(input("Enter Prime number q (e.g., 7): "))
    msg_in = int(input(f"Enter Message number (must be < {p_in*q_in}): "))

    c, m = rsa_algo(p_in, q_in, msg_in)
    print(f"Encrypted: {c}")
    print(f"Decrypted: {m}")

except ValueError:
    print("Please enter valid integers.")