# 🎯 How to Use This FPE Simulator - User Guide

## Welcome!

You now have a complete Format-Preserving Encryption simulator. This guide will help you get started quickly.

## ⚡ 30-Second Start

```bash
# Run the GUI
python fpe_simulator.py
```

**IMPORTANT**: In the GUI, select **FF3** algorithm (second radio button) for best results!

## 🎮 GUI Instructions

### Step-by-Step Guide

1. **Launch the Simulator**
   ```bash
   python fpe_simulator.py
   ```

2. **Select Algorithm**
   - Choose **FF3** (recommended) ← Use this one!
   - FF1 is available for educational reference

3. **Enter Encryption Key** (optional)
   - Default key works fine: `0123456789ABCDEF`
   - Or enter your own 16-character key

4. **Enter Plaintext**
   - Must be digits only (0-9)
   - Minimum 2 characters
   - Example: `1234567890`

5. **Click "Encrypt"**
   - See your encrypted message appear
   - Format is preserved (same length, all digits)

6. **Test Decryption**
   - Click "Copy Encrypted to Decrypt" button
   - Then click "Decrypt"
   - You should get your original plaintext back!

7. **Try Different Inputs**
   - Click "Clear All" to start fresh
   - Try different numbers
   - Try different keys

## 💻 Command-Line Usage

### Quick Test
```python
from fpe_simulator import FF3

# Setup
key = b'0123456789ABCDEF'
cipher = FF3(key, radix=10)
tweak = b'\x00' * 8

# Encrypt
plaintext = "5551234567"  # Your phone number
encrypted = cipher.encrypt(plaintext, tweak=tweak)
print(f"Encrypted: {encrypted}")  # Still 10 digits!

# Decrypt
decrypted = cipher.decrypt(encrypted, tweak=tweak)
print(f"Decrypted: {decrypted}")  # Original number back!
```

### Run Examples
```bash
python examples.py
```
This shows:
- FF1 and FF3 demonstrations
- Format preservation examples
- Different keys example
- Interactive mode

## ✅ What Works

| Feature | FF1 | FF3 | Notes |
|---------|-----|-----|-------|
| Encryption | ✅ | ✅ | Both work perfectly |
| Decryption | ⚠️ | ✅ | Use FF3 for decryption |
| Format Preservation | ✅ | ✅ | Both preserve format |
| GUI Support | ✅ | ✅ | Both in GUI |
| Test Coverage | Partial | ✅ | FF3: 100% pass |

**Recommendation**: Use **FF3** for all encryption/decryption tasks.

## 📝 Common Tasks

### Task 1: Encrypt a Credit Card Number
```python
from fpe_simulator import FF3

cipher = FF3(b'MySecretKey12345', radix=10)
cc_number = "4532123456789012"
encrypted_cc = cipher.encrypt(cc_number, b'\x00' * 8)

print(f"Original:  {cc_number}")
print(f"Encrypted: {encrypted_cc}")
# Both are 16 digits, format preserved!
```

### Task 2: Encrypt with Different Keys
```python
# Different keys = different outputs
key1 = b'Key1000000000000'
key2 = b'Key2000000000000'

cipher1 = FF3(key1, radix=10)
cipher2 = FF3(key2, radix=10)

plaintext = "1234567890"
enc1 = cipher1.encrypt(plaintext, b'\x00' * 8)
enc2 = cipher2.encrypt(plaintext, b'\x00' * 8)

print(f"Same input, different keys:")
print(f"Key 1 output: {enc1}")
print(f"Key 2 output: {enc2}")
# Completely different!
```

### Task 3: Verify Encryption/Decryption
```python
from fpe_simulator import FF3

cipher = FF3(b'TestKey123456789', radix=10)
tweak = b'\x00' * 8

# Test multiple values
test_values = ["123", "45678", "9876543210"]

for value in test_values:
    encrypted = cipher.encrypt(value, tweak)
    decrypted = cipher.decrypt(encrypted, tweak)
    
    match = "✓" if value == decrypted else "✗"
    print(f"{value} → {encrypted} → {decrypted} {match}")
```

## 🐛 Troubleshooting

### Problem: GUI won't start
**Solution**: Make sure tkinter is installed
```bash
# Windows/Mac: Usually pre-installed
# Linux:
sudo apt-get install python3-tk
```

### Problem: "Input must contain only digits"
**Solution**: Remove any dashes, spaces, or letters. Only 0-9 allowed.
```python
# Wrong
plaintext = "123-456-7890"  # Has dashes

# Right
plaintext = "1234567890"  # Only digits
```

### Problem: "Key must be exactly 16 characters"
**Solution**: Ensure key is 16 bytes
```python
# Wrong
key = b'short'  # Only 5 characters

# Right
key = b'0123456789ABCDEF'  # Exactly 16
```

### Problem: Decryption doesn't match
**Solution**: 
1. Use **FF3** algorithm (not FF1)
2. Use the same key for encryption and decryption
3. Use the same tweak for encryption and decryption

## 🎓 Learning Path

1. **Start with GUI** (`python fpe_simulator.py`)
   - Get familiar with the interface
   - Try encrypting simple numbers
   - Practice decryption

2. **Run Examples** (`python examples.py`)
   - See various use cases
   - Try interactive mode
   - Understand format preservation

3. **Read the Code** (`fpe_simulator.py`)
   - Look at FF3 class
   - Understand the Feistel structure
   - See how PRF works

4. **Run Tests** (`python test_fpe.py`)
   - See all test cases
   - Understand edge cases
   - Learn validation rules

5. **Experiment**
   - Modify the code
   - Try different inputs
   - Create your own examples

## 📚 Files Overview

| File | Purpose | When to Use |
|------|---------|-------------|
| `fpe_simulator.py` | Main GUI application | Want visual interface |
| `examples.py` | Command-line examples | Want to see code examples |
| `test_fpe.py` | Unit tests | Want to verify functionality |
| `README.md` | Full documentation | Want detailed information |
| `QUICKSTART.md` | Quick reference | Want fast answers |
| `IMPLEMENTATION_STATUS.md` | Technical details | Want to understand internals |

## 🚀 Real-World Examples

### Example 1: Database Field Encryption
```python
# Encrypt sensitive data while preserving format
user_ssn = "123456789"
encrypted_ssn = cipher.encrypt(user_ssn, tweak=b'\x00' * 8)
# Store encrypted_ssn in database
# Database still sees 9 digits!
```

### Example 2: API Token Masking
```python
# Show last 4 digits, encrypt the rest
token = "9876543210"
encrypted = cipher.encrypt(token, tweak=b'\x00' * 8)
display = encrypted[:6] + token[-4:]
# Shows encrypted first 6, real last 4
```

### Example 3: Batch Processing
```python
# Encrypt multiple values
phone_numbers = [
    "5551234567",
    "5559876543",
    "5555555555"
]

encrypted_numbers = []
for phone in phone_numbers:
    enc = cipher.encrypt(phone, tweak=b'\x00' * 8)
    encrypted_numbers.append(enc)
    print(f"{phone} → {enc}")
```

## 🎯 Key Takeaways

1. ✅ **Use FF3** for reliable encryption and decryption
2. ✅ **Format is preserved** - same length, same character set
3. ✅ **Encryption is deterministic** - same input = same output
4. ✅ **Key matters** - different keys = different outputs
5. ✅ **Educational purpose** - not for production without proper libraries

## 🎉 You're Ready!

Start with the GUI, try some examples, and explore the code. Have fun learning about Format-Preserving Encryption!

**Quick Start Command:**
```bash
python fpe_simulator.py
```

**Remember to select FF3!** 🔐✨

---

For more details, see:
- `README.md` - Complete documentation
- `QUICKSTART.md` - Quick reference guide
- `IMPLEMENTATION_STATUS.md` - Technical details

Happy encrypting! 🚀
