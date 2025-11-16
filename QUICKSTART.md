# Quick Start Guide

## Format-Preserving Encryption Simulator

### What is Format-Preserving Encryption?

Format-Preserving Encryption (FPE) encrypts data while maintaining its original format. For example:
- Credit card number: `1234-5678-9012-3456` → `8765-4321-0987-6543` (still looks like a credit card)
- Phone number: `555-123-4567` → `987-654-3210` (still looks like a phone number)

### Quick Start in 3 Steps

#### 1. Run the GUI Simulator

```bash
python fpe_simulator.py
```

#### 2. Try the Examples

```bash
python examples.py
```

#### 3. Run Tests

```bash
python test_fpe.py
```

### Basic Usage Example

```python
from fpe_simulator import FF1

# Create cipher with a key
key = b'0123456789ABCDEF'
cipher = FF1(key, radix=10)

# Encrypt
plaintext = "1234567890"
encrypted = cipher.encrypt(plaintext)
print(f"Encrypted: {encrypted}")

# Decrypt
decrypted = cipher.decrypt(encrypted)
print(f"Decrypted: {decrypted}")
```

### GUI Interface Guide

```
┌─────────────────────────────────────────────────┐
│  Format-Preserving Encryption Simulator        │
├─────────────────────────────────────────────────┤
│                                                 │
│  Algorithm:  ○ FF1    ○ FF3                    │
│                                                 │
│  Key: [0123456789ABCDEF____________]           │
│                                                 │
│  Plaintext: [1234567890____________]           │
│                                                 │
│  [Encrypt]                                      │
│                                                 │
│  Encrypted: 8765432109 (example)                │
│                                                 │
│  Decrypt: [8765432109____________]             │
│                                                 │
│  [Decrypt]  [Copy Encrypted]                    │
│                                                 │
│  Decrypted: 1234567890                          │
│                                                 │
│  [Clear All]                                    │
│                                                 │
└─────────────────────────────────────────────────┘
```

### Common Use Cases

#### 1. Credit Card Encryption
```python
cc_number = "4532123456789012"
encrypted_cc = cipher.encrypt(cc_number)
# Still 16 digits, looks like a credit card
```

#### 2. SSN Encryption
```python
ssn = "123456789"
encrypted_ssn = cipher.encrypt(ssn)
# Still 9 digits
```

#### 3. Phone Number Encryption
```python
phone = "5551234567"
encrypted_phone = cipher.encrypt(phone)
# Still 10 digits
```

### Troubleshooting

**Q: GUI won't start?**  
A: Install tkinter: `pip install tk` or on Linux: `sudo apt-get install python3-tk`

**Q: "Input must contain only digits" error?**  
A: Currently supports only 0-9. Remove any dashes, spaces, or letters.

**Q: How do I encrypt letters?**  
A: Change radix to 36 for alphanumeric:
```python
cipher = FF1(key, radix=36)
```

**Q: Is this production-ready?**  
A: No, this is for education. Use NIST-certified libraries for production.

### Next Steps

1. ✅ Run the GUI and try encrypting some numbers
2. ✅ Check out `examples.py` for more use cases
3. ✅ Read `README.md` for detailed documentation
4. ✅ Run `test_fpe.py` to see all test cases
5. ✅ Experiment with different keys and inputs

### Key Points to Remember

- **Format is preserved**: Same length, same character set
- **Deterministic**: Same input + same key = same output
- **Reversible**: Encryption can be decrypted with the same key
- **Secure**: Different keys produce completely different outputs

### Example Session

```
$ python examples.py

FF1 Algorithm Demonstration
====================================

Original:  1234567890
Encrypted: 6789012345
Decrypted: 1234567890
✓ Verification: SUCCESS
```

Enjoy exploring format-preserving encryption! 🔐
