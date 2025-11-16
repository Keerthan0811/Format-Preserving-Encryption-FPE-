from fpe_simulator import FF1

key = b'0123456789ABCDEF'
cipher = FF1(key, radix=10)
plaintext = '12'

print(f"Original: {plaintext}")
print(f"Length: {len(plaintext)}, u={len(plaintext)//2}, v={len(plaintext)-len(plaintext)//2}")
print()

# Manual encryption
n = len(plaintext)
u = n // 2
v = n - u
A = plaintext[:u]
B = plaintext[u:]

print("=== ENCRYPTION ===")
print(f"Initial: A='{A}' (len={len(A)}), B='{B}' (len={len(B)})")

for i in range(10):
    prf_input = bytes([i]) + A.encode('utf-8')
    prf_output = cipher._prf(prf_input)
    y = int.from_bytes(prf_output, byteorder='big')
    
    len_B = len(B)
    num_B = cipher._num_radix(B)
    c = (num_B + y) % (cipher.radix ** len_B)
    C = cipher._str_radix(c, len_B)
    
    print(f"Round {i}: A='{A}', B='{B}' -> C='{C}' (len={len(C)})")
    print(f"         num_B={num_B}, y mod 10^{len_B}={y % (10**len_B)}, c={c}")
    
    A = B
    B = C
    print(f"         After swap: A='{A}', B='{B}'")

encrypted = A + B
print(f"\nFinal encrypted: '{encrypted}'")
print()

# Now decrypt
print("=== DECRYPTION ===")
A = encrypted[:u]
B = encrypted[u:]
print(f"Initial: A='{A}' (len={len(A)}), B='{B}' (len={len(B)})")

for i in range(9, -1, -1):
    if i % 2 == 0:
        len_output = v
    else:
        len_output = u
    
    prev_B = A
    prf_input = bytes([i]) + prev_B.encode('utf-8')
    prf_output = cipher._prf(prf_input)
    y = int.from_bytes(prf_output, byteorder='big')
    
    num_B = cipher._num_radix(B)
    num_prev_A = (num_B - y) % (cipher.radix ** len_output)
    prev_A = cipher._str_radix(num_prev_A, len_output)
    
    print(f"Round {i}: Current A='{A}', B='{B}'")
    print(f"         prev_B={prev_B}, num_B={num_B}, y mod 10^{len_output}={y % (10**len_output)}")
    print(f"         prev_A='{prev_A}' (len={len(prev_A)})")
    
    A = prev_A
    B = prev_B
    print(f"         After reverse: A='{A}', B='{B}'")

decrypted = A + B
print(f"\nFinal decrypted: '{decrypted}'")
print(f"Original:        '{plaintext}'")
print(f"Match: {decrypted == plaintext}")
