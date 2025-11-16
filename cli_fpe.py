"""
Command-Line Interface for Format-Preserving Encryption
Simple interactive CLI for encrypting and decrypting messages
"""

from fpe_simulator import FF3
import sys


def main():
    """Main CLI function"""
    print("=" * 60)
    print("Format-Preserving Encryption CLI (FF3-1)")
    print("=" * 60)
    
    # Get key
    key_input = input("\nEnter encryption key (16 characters) [default: 0123456789ABCDEF]: ").strip()
    if not key_input:
        key_input = "0123456789ABCDEF"
    
    if len(key_input) != 16:
        print("Error: Key must be exactly 16 characters!")
        sys.exit(1)
    
    # Initialize cipher
    cipher = FF3(key_input.encode('utf-8'))
    print(f"\n✓ Cipher initialized with key: {key_input}")
    
    while True:
        print("\n" + "=" * 60)
        print("Options:")
        print("  1. Encrypt")
        print("  2. Decrypt")
        print("  3. Exit")
        print("=" * 60)
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == '1':
            # Encrypt
            plaintext = input("\nEnter plaintext to encrypt: ").strip()
            if not plaintext:
                print("Error: Plaintext cannot be empty!")
                continue
            
            try:
                ciphertext = cipher.encrypt(plaintext, tweak=b'\x00' * 8)
                print(f"\n✓ Plaintext:  {plaintext}")
                print(f"✓ Encrypted:  {ciphertext}")
            except Exception as e:
                print(f"Error: {str(e)}")
        
        elif choice == '2':
            # Decrypt
            ciphertext = input("\nEnter ciphertext to decrypt: ").strip()
            if not ciphertext:
                print("Error: Ciphertext cannot be empty!")
                continue
            
            try:
                plaintext = cipher.decrypt(ciphertext, tweak=b'\x00' * 8)
                print(f"\n✓ Ciphertext: {ciphertext}")
                print(f"✓ Decrypted:  {plaintext}")
            except Exception as e:
                print(f"Error: {str(e)}")
        
        elif choice == '3':
            print("\nGoodbye!")
            sys.exit(0)
        
        else:
            print("Invalid option! Please select 1, 2, or 3.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting...")
        sys.exit(0)