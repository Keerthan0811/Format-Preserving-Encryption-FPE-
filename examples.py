"""
Example usage of FF3 algorithm without GUI
Demonstrates encryption and decryption with text, numbers, and spaces
"""

from fpe_simulator import FF3


def demonstrate_ff3_numbers():
    """Demonstrate FF3 encryption with numbers"""
    print("=" * 60)
    print("FF3-1 Algorithm - Numbers Demonstration")
    print("=" * 60)
    
    # Initialize FF3 cipher with a key
    key = b'0123456789ABCDEF'  # 16-byte key
    cipher = FF3(key)
    tweak = b'\x00' * 8  # 8-byte tweak
    
    # Test cases with numbers
    test_cases = [
        "1234567890",
        "555123456",
        "9876543210",
        "1111111111",
        "0000000000"
    ]
    
    for plaintext in test_cases:
        print(f"\nOriginal:  {plaintext}")
        
        # Encrypt
        encrypted = cipher.encrypt(plaintext, tweak=tweak)
        print(f"Encrypted: {encrypted}")
        
        # Decrypt
        decrypted = cipher.decrypt(encrypted, tweak=tweak)
        print(f"Decrypted: {decrypted}")
        
        # Verify
        if plaintext == decrypted:
            print("✓ Verification: SUCCESS")
        else:
            print("✗ Verification: FAILED")
    
    print("\n" + "=" * 60)


def demonstrate_ff3_text():
    """Demonstrate FF3 encryption with text"""
    print("\n" + "=" * 60)
    print("FF3-1 Algorithm - Text Demonstration")
    print("=" * 60)
    
    # Initialize FF3 cipher with a key
    key = b'0123456789ABCDEF'  # 16-byte key
    cipher = FF3(key)
    tweak = b'\x00' * 8  # 8-byte tweak
    
    # Test cases with text and numbers
    test_cases = [
        "Hello World",
        "SECRET MESSAGE",
        "abc123",
        "Testing 2024",
        "Format Preserving Encryption"
    ]
    
    for plaintext in test_cases:
        print(f"\nOriginal:  '{plaintext}'")
        
        # Encrypt
        encrypted = cipher.encrypt(plaintext, tweak=tweak)
        print(f"Encrypted: '{encrypted}'")
        
        # Decrypt
        decrypted = cipher.decrypt(encrypted, tweak=tweak)
        print(f"Decrypted: '{decrypted}'")
        
        # Verify
        if plaintext == decrypted:
            print("✓ Verification: SUCCESS")
        else:
            print("✗ Verification: FAILED")
    
    print("\n" + "=" * 60)


def demonstrate_format_preservation():
    """Demonstrate that format is preserved"""
    print("\n" + "=" * 60)
    print("Format Preservation Demonstration")
    print("=" * 60)
    
    key = b'SecureKey1234567'
    cipher = FF3(key)
    tweak = b'\x00' * 8
    
    print("\nNotice how the length and character set are preserved:")
    print("-" * 60)
    
    test_cases = [
        ("ab", "2 characters"),
        ("Test", "4 characters"),
        ("Hello World", "11 characters (with space)"),
        ("ABC 123 XYZ", "11 characters (mixed)"),
        ("Secret Message 2024", "19 characters"),
    ]
    
    for plaintext, description in test_cases:
        encrypted = cipher.encrypt(plaintext, tweak=tweak)
        print(f"{description:25} | '{plaintext}' → '{encrypted}'")
        
        # Verify format preservation
        assert len(plaintext) == len(encrypted), "Length not preserved!"
    
    print("-" * 60)
    print("✓ All formats preserved successfully!")


def demonstrate_different_keys():
    """Demonstrate that different keys produce different outputs"""
    print("\n" + "=" * 60)
    print("Different Keys Demonstration")
    print("=" * 60)
    
    plaintext = "Hello World"
    
    keys = [
        b'Key1000000000000',
        b'Key2000000000000',
        b'Key3000000000000',
    ]
    
    print(f"\nOriginal plaintext: '{plaintext}'")
    print("-" * 60)
    
    for i, key in enumerate(keys, 1):
        cipher = FF3(key)
        encrypted = cipher.encrypt(plaintext, b'\x00' * 8)
        print(f"Key {i}: {key.decode('utf-8')} → '{encrypted}'")
    
    print("-" * 60)
    print("✓ Different keys produce different ciphertexts!")


def interactive_mode():
    """Interactive mode for user input"""
    print("\n" + "=" * 60)
    print("Interactive Mode")
    print("=" * 60)
    
    print("\nUsing FF3-1 Algorithm")
    
    key_input = input("Enter 16-character key (or press Enter for default): ").strip()
    if not key_input:
        key = b'0123456789ABCDEF'
        print("Using default key: 0123456789ABCDEF")
    else:
        if len(key_input) != 16:
            print("Error: Key must be exactly 16 characters!")
            return
        key = key_input.encode('utf-8')
    
    plaintext = input("Enter plaintext (letters, numbers, and spaces): ").strip()
    
    # Check if all characters are supported
    supported_chars = FF3.CHARSET
    invalid_chars = [char for char in plaintext if char not in supported_chars]
    if invalid_chars:
        print(f"Error: Unsupported characters: {', '.join(set(invalid_chars))}")
        print("Supported: a-z, A-Z, 0-9, and space")
        return
    
    if len(plaintext) < 2:
        print("Error: Plaintext must be at least 2 characters!")
        return
    
    try:
        cipher = FF3(key)
        tweak = b'\x00' * 8
        encrypted = cipher.encrypt(plaintext, tweak=tweak)
        decrypted = cipher.decrypt(encrypted, tweak=tweak)
        
        print(f"\nOriginal:  '{plaintext}'")
        print(f"Encrypted: '{encrypted}'")
        print(f"Decrypted: '{decrypted}'")
        
        if plaintext == decrypted:
            print("\n✓ Encryption and decryption successful!")
        else:
            print("\n✗ Error: Decryption does not match original!")
            
    except Exception as e:
        print(f"\nError: {str(e)}")


def main():
    """Main function"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 58 + "║")
    print("║" + " Format-Preserving Encryption Examples ".center(58) + "║")
    print("║" + " " * 58 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # Run demonstrations
    demonstrate_ff3_numbers()
    demonstrate_ff3_text()
    demonstrate_format_preservation()
    demonstrate_different_keys()
    
    # Interactive mode
    print("\n")
    response = input("Would you like to try interactive mode? (y/n): ").strip().lower()
    if response == 'y':
        interactive_mode()
    
    print("\n" + "=" * 60)
    print("Thank you for using the FPE Simulator!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
