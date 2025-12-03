# debug_fpe_decrypt.py
from fpe_simulator import FF3

def debug_decrypt(cipher, ciphertext, tweak=b'\x00'*8):
    print("==== FF3 DECRYPT DEBUG RUN ====\n")
    print("Ciphertext:", ciphertext)
    print("Tweak:", tweak.hex())
    print("Charset length (radix):", cipher.radix)
    print()

    n = len(ciphertext)
    u = n // 2
    v = n - u

    A = ciphertext[:u]
    B = ciphertext[u:]

    TL = tweak[:4]
    TR = tweak[4:]

    print("Initial split:")
    print("A =", A, "(len", u, ")")
    print("B =", B, "(len", v, ")")
    print("\n=========================\n")

    # Reverse round order: 7 → 0
    for i in range(7, -1, -1):
        print(f"--- ROUND {i} (DECRYPT) ---")

        # IMPORTANT: swap happens BEFORE processing in decryption
        print("Swap A <-> B BEFORE decryption step")
        A, B = B, A
        u, v = v, u
        print("A =", A)
        print("B =", B)

        # choose tweak part same as encryption
        tweak_part = TR if i % 2 == 0 else TL
        print("Tweak part used:", tweak_part.hex())

        # PRF input = round_number || B
        prf_input = bytes([i]) + B.encode('utf-8')
        print("PRF input (hex):", prf_input.hex())

        # PRF output = first 16 bytes of HMAC
        prf_output = cipher._prf(prf_input, tweak_part)
        print("PRF output (hex):", prf_output.hex())

        # y = big integer from PRF
        y = int.from_bytes(prf_output, "big")
        print("y (as integer):", y)

        # Convert A to number
        digits_A = [cipher.char_to_idx[ch] for ch in A]
        num_A = cipher._num_radix(A)
        print("A before update:", A)
        print("Digits of A:", digits_A)
        print("num_A:", num_A)

        # modulus = radix^len(A)
        modulus = cipher.radix ** len(A)
        print("Modulus (radix^len(A)):", modulus)

        # MAIN DECRYPTION STEP:
        # Encryption used: (num_A + y) % mod
        # Decryption uses: (num_A - y) % mod
        c = (num_A - y) % modulus
        print("c = (num_A - y) % modulus =", c)

        # Convert c back to string → update A
        C = cipher._str_radix(c, len(A))
        print("C (updated plaintext side):", C)

        # A becomes the updated string
        A = C

        print("A after update =", A)
        print("B unchanged   =", B)
        print("\n-------------------------\n")

    print("==== FINAL PLAINTEXT ====")
    print("Plaintext =", A + B)
    print("==========================")


if __name__ == "__main__":
    # MAKE SURE THIS KEY MATCHES THE ONE USED DURING ENCRYPTION
    key = b"0123456789ABCDEF"  # <-- change this if you used a different key

    cipher = FF3(key)

    tweak = b"\x00" * 8

    # YOUR CIPHERTEXT
    ciphertext = "1gPVEKyUyhT"

    debug_decrypt(cipher, ciphertext, tweak=tweak)
