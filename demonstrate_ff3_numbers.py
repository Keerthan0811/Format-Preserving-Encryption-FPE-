import pytest
from examples import demonstrate_ff3_numbers
from fpe_simulator import FF3


def test_ff3_round_trip_preserves_text():
    key = b'0123456789ABCDEF'
    cipher = FF3(key)
    plaintext = "FF3Test123"
    ciphertext = cipher.encrypt(plaintext, tweak=b'\x00' * 8)
    decrypted = cipher.decrypt(ciphertext, tweak=b'\x00' * 8)

    assert decrypted == plaintext
    assert len(ciphertext) == len(plaintext)
    assert all(ch in FF3.CHARSET for ch in ciphertext)


def test_ff3_format_preservation_for_variations():
    key = b'SecureKey1234567'
    cipher = FF3(key)
    samples = [
        "ab",
        "Test",
        "Hello World",
        "ABC 123 XYZ",
        "Secret Message 2024",
    ]

    for plaintext in samples:
        ciphertext = cipher.encrypt(plaintext, tweak=b'\x00' * 8)
        assert len(ciphertext) == len(plaintext)
        assert all(ch in FF3.CHARSET for ch in ciphertext)
        assert ciphertext != plaintext  # ensures transformation occurs
        assert cipher.decrypt(ciphertext, tweak=b'\x00' * 8) == plaintext


def test_demonstrate_ff3_numbers_shows_success(capsys):
    demonstrate_ff3_numbers()
    captured = capsys.readouterr()
    assert "Verification: SUCCESS" in captured.out