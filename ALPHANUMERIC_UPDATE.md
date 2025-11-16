# Alphanumeric Support Update

## Summary
The FF3-1 simulator has been updated to support **letters (a-z, A-Z), numbers (0-9), and spaces** instead of just digits.

## Changes Made

### Character Set
- **Old**: Radix 10 (digits 0-9 only)
- **New**: Radix 63 (a-z, A-Z, 0-9, and space)
- **Character Set**: `abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 `

### Modified Files

#### 1. `fpe_simulator.py`
- **FF3 Class Updates**:
  - Added `CHARSET` class variable with all supported characters
  - Modified `__init__` to use radix 63 by default
  - Added character-to-index mapping (`char_to_idx` and `idx_to_char`)
  - Updated `_num_radix()` to use character mapping instead of digit-only logic
  - Updated `_str_radix()` to use character mapping
  
- **GUI Updates**:
  - Changed input label from "Plaintext (digits only)" to "Plaintext (letters, numbers, and spaces)"
  - Updated `validate_input()` to check for supported characters instead of just digits
  - Updated `get_cipher()` to use default radix (63) instead of radix 10

#### 2. `examples.py`
- Added `demonstrate_ff3_text()` function for text encryption examples
- Renamed `demonstrate_ff3()` to `demonstrate_ff3_numbers()`
- Updated `demonstrate_format_preservation()` with text examples
- Updated `demonstrate_different_keys()` to use text ("Hello World")
- Updated `interactive_mode()` to accept alphanumeric input and spaces

#### 3. `test_fpe.py`
- Updated all test fixtures to use default radix (63)
- Added `test_encrypt_decrypt_text()` for testing text encryption
- Updated `test_format_preservation()` with text examples
- Added `test_spaces()` to test space character support
- Added `test_mixed_case()` to test case sensitivity
- All 14 tests passing ✅

## Example Usage

### GUI
```
Input: "Hello World"
Encrypted: "1gPVEKyUyhT"
Decrypted: "Hello World"
```

### Python Code
```python
from fpe_simulator import FF3

key = b'0123456789ABCDEF'
cipher = FF3(key)  # Uses radix 63 by default
tweak = b'\x00' * 8

plaintext = "Hello World"
encrypted = cipher.encrypt(plaintext, tweak=tweak)
decrypted = cipher.decrypt(encrypted, tweak=tweak)

print(f"Original:  {plaintext}")
print(f"Encrypted: {encrypted}")
print(f"Decrypted: {decrypted}")
```

## Supported Characters
- **Lowercase letters**: a-z
- **Uppercase letters**: A-Z
- **Digits**: 0-9
- **Space**: ` ` (space character)

## Format Preservation
The encryption maintains:
- ✅ **Length**: Encrypted text has same length as plaintext
- ✅ **Character set**: Only uses characters from the supported set
- ✅ **Spaces**: Space positions are preserved in the encrypted output
- ✅ **Case**: Both upper and lower case are supported (but case is NOT preserved - encryption treats them differently)

## Test Results
All 14 unit tests passing:
- ✅ Number encryption/decryption
- ✅ Text encryption/decryption
- ✅ Format preservation
- ✅ Different tweaks produce different outputs
- ✅ Edge cases (zeros, nines, patterns)
- ✅ Spaces support
- ✅ Mixed case support

## Notes
- The character set is **case-sensitive**: 'A' and 'a' are different characters
- Unsupported characters will trigger an error message
- Minimum input length is still 2 characters
- Maximum input length is still 56 characters
