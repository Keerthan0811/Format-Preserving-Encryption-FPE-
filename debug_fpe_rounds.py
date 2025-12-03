# debug_fpe_rounds.py
from fpe_simulator import FF3

def debug_encrypt(cipher, plaintext, tweak=b'\x00'*8):
    print("==== FF3 DEBUG RUN ====\n")
    print("Plaintext:", plaintext)
    print("Tweak:", tweak.hex())
    print("Charset length (radix):", cipher.radix)
    print()

    n = len(plaintext)
    u = n // 2
    v = n - u

    A = plaintext[:u]
    B = plaintext[u:]

    TL = tweak[:4]
    TR = tweak[4:]

    print("Initial split:")
    print("A =", A, "(len", u, ")")
    print("B =", B, "(len", v, ")")
    print("\n=========================\n")

    for i in range(8):
        print(f"--- ROUND {i} ---")

        # 1) Choose tweak half
        tweak_part = TR if i % 2 == 0 else TL
        print("Tweak part used:", tweak_part.hex())

        # 2) Build PRF input = round byte + B-encoded
        prf_input = bytes([i]) + B.encode('utf-8')
        print("PRF input (hex):", prf_input.hex())

        # 3) Compute PRF output
        prf_output = cipher._prf(prf_input, tweak_part)
        print("PRF output (hex):", prf_output.hex())

        # 4) Convert PRF output into integer y
        y = int.from_bytes(prf_output, "big")
        print("y (as integer):", y)

        # 5) Convert A -> integer (radix conversion)
        digits_A = [cipher.char_to_idx[ch] for ch in A]
        num_A = cipher._num_radix(A)
        print("A before update:", A)
        print("Digits of A:", digits_A)
        print("num_A:", num_A)

        # 6) Compute modulus = radix^len(A)
        modulus = cipher.radix ** len(A)
        print("Modulus (radix^len(A)):", modulus)

        # 7) Compute new c = (num_A + y) % modulus
        c = (num_A + y) % modulus
        print("c = (num_A + y) % modulus =", c)

        # 8) Convert c back to string C
        C = cipher._str_radix(c, len(A))
        print("C (updated A side as string):", C)

        # 9) Swap halves
        print("Swapping halves: A <- B , B <- C")
        A, B = B, C  
        u, v = v, u  

        print("New A:", A)
        print("New B:", B)
        print("\n-------------------------\n")

    print("==== FINAL CIPHERTEXT ====")
    print("Ciphertext =", A + B)
    print("==========================")

if __name__ == "__main__":
    # IMPORTANT: use the SAME key you used in the GUI
    key = b"0123456789ABCDEF"    # <- change here if needed

    cipher = FF3(key)

    # SAME tweak you used in GUI (default is 0000000000000000)
    tweak = b"\x00" * 8

    plaintext = "Hello World"
    debug_encrypt(cipher, plaintext, tweak=tweak)
