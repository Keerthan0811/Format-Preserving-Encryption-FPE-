"""
Format-Preserving Encryption (FPE) Simulator
Implements FF3-1 algorithm for educational purposes

This simulator provides a user-friendly interface for encrypting and decrypting
messages using FF3-1 format-preserving encryption algorithm.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import hashlib
import hmac
from typing import Tuple, Optional


class FF3:
    """
    FF3-1 Algorithm Implementation
    Based on NIST SP 800-38G Rev. 1
    Supports alphanumeric characters (a-z, A-Z, 0-9) and space
    """
    
    # Character set: lowercase + uppercase + digits + space
    # Total: 26 + 26 + 10 + 1 = 63 characters
    CHARSET = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 '
    
    def __init__(self, key: bytes, radix: int = None):
        """
        Initialize FF3-1 cipher
        
        Args:
            key: Encryption key (16, 24, or 32 bytes)
            radix: Base of the alphabet (default: 63 for alphanumeric + space)
        """
        self.key = key
        self.radix = radix if radix is not None else len(self.CHARSET)
        self.min_len = 2
        self.max_len = 56
        
        # Create character to index mapping
        self.char_to_idx = {char: idx for idx, char in enumerate(self.CHARSET)}
        self.idx_to_char = {idx: char for idx, char in enumerate(self.CHARSET)}
    
    def _prf(self, data: bytes, tweak_part: bytes) -> bytes:
        """Pseudo-Random Function using HMAC"""
        combined = self.key + tweak_part + data
        return hmac.new(self.key, combined, hashlib.sha256).digest()[:16]
    
    def _num_radix(self, x: str) -> int:
        """Convert string to integer using character mapping"""
        result = 0
        for char in x:
            if char not in self.char_to_idx:
                raise ValueError(f"Character '{char}' not in supported character set")
            digit = self.char_to_idx[char]
            result = result * self.radix + digit
        return result
    
    def _str_radix(self, num: int, length: int) -> str:
        """Convert integer to string using character mapping"""
        if num == 0:
            return self.CHARSET[0] * length
        
        result = []
        while num > 0:
            remainder = num % self.radix
            result.append(self.idx_to_char[remainder])
            num //= self.radix
        
        while len(result) < length:
            result.append(self.CHARSET[0])
        
        return ''.join(reversed(result))
    
    def encrypt(self, plaintext: str, tweak: bytes = b'\x00' * 8) -> str:
        """
        Encrypt plaintext using FF3-1 algorithm
        
        Args:
            plaintext: Input string to encrypt
            tweak: 8-byte tweak value
            
        Returns:
            Encrypted string
        """
        n = len(plaintext)
        
        if n < self.min_len or n > self.max_len:
            raise ValueError(f"Input length must be between {self.min_len} and {self.max_len}")
        
        if len(tweak) != 8:
            raise ValueError("Tweak must be exactly 8 bytes")
        
        # Split into left and right
        u = n // 2
        v = n - u
        A = plaintext[:u]
        B = plaintext[u:]
        
        # Split tweak
        TL = tweak[:4]
        TR = tweak[4:]
        
        # 8 rounds of Feistel
        for i in range(8):
            # Alternate between TL and TR
            if i % 2 == 0:
                tweak_part = TR
            else:
                tweak_part = TL
            
            # Create PRF input
            prf_input = bytes([i]) + B.encode('utf-8')
            prf_output = self._prf(prf_input, tweak_part)
            
            # Convert to integer
            y = int.from_bytes(prf_output, byteorder='big')
            
            # Calculate new value
            num_A = self._num_radix(A)
            c = (num_A + y) % (self.radix ** u)
            
            # Convert back to string
            C = self._str_radix(c, u)
            
            # Swap
            A, B = B, C
            u, v = v, u
        
        return A + B
    
    def decrypt(self, ciphertext: str, tweak: bytes = b'\x00' * 8) -> str:
        """
        Decrypt ciphertext using FF3-1 algorithm
        
        Args:
            ciphertext: Encrypted string
            tweak: 8-byte tweak value (must match encryption)
            
        Returns:
            Decrypted plaintext
        """
        n = len(ciphertext)
        
        if n < self.min_len or n > self.max_len:
            raise ValueError(f"Input length must be between {self.min_len} and {self.max_len}")
        
        if len(tweak) != 8:
            raise ValueError("Tweak must be exactly 8 bytes")
        
        # Split into left and right (same as encryption)
        u = n // 2
        v = n - u
        A = ciphertext[:u]
        B = ciphertext[u:]
        
        # Split tweak
        TL = tweak[:4]
        TR = tweak[4:]
        
        # 8 rounds in reverse
        for i in range(7, -1, -1):
            # Swap first (reverse of encryption)
            u, v = v, u
            A, B = B, A
            
            # Alternate between TL and TR
            if i % 2 == 0:
                tweak_part = TR
            else:
                tweak_part = TL
            
            # Create PRF input (using B which is now the previous A)
            prf_input = bytes([i]) + B.encode('utf-8')
            prf_output = self._prf(prf_input, tweak_part)
            
            # Convert to integer
            y = int.from_bytes(prf_output, byteorder='big')
            
            # Calculate original value
            num_A = self._num_radix(A)
            c = (num_A - y) % (self.radix ** u)
            
            # Convert back to string
            C = self._str_radix(c, u)
            
            # Update A with the result
            A = C
        
        return A + B


class FPESimulatorGUI:
    """GUI Application for FPE Simulator"""
    
    def __init__(self, root):
        """Initialize the GUI"""
        self.root = root
        self.root.title("Format-Preserving Encryption Simulator")
        self.root.geometry("700x600")
        
        # Default key (16 bytes for AES-128)
        self.key = b'0123456789ABCDEF'
        
        # Create GUI components
        self.create_widgets()
    
    def create_widgets(self):
        """Create and layout GUI widgets"""
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="Format-Preserving Encryption Simulator (FF3-1)", 
                                font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Key input
        key_frame = ttk.LabelFrame(main_frame, text="Encryption Key", padding="10")
        key_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(key_frame, text="Key (16 characters):").grid(row=0, column=0, sticky=tk.W)
        self.key_entry = ttk.Entry(key_frame, width=40)
        self.key_entry.insert(0, "0123456789ABCDEF")
        self.key_entry.grid(row=0, column=1, padx=5)
        
        # Plaintext input
        input_frame = ttk.LabelFrame(main_frame, text="Input", padding="10")
        input_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(input_frame, text="Plaintext (letters, numbers, and spaces):").grid(row=0, column=0, sticky=tk.W)
        self.plaintext_entry = ttk.Entry(input_frame, width=50)
        self.plaintext_entry.grid(row=1, column=0, columnspan=2, pady=5)
        
        # Encrypt button
        encrypt_btn = ttk.Button(input_frame, text="Encrypt", command=self.encrypt_message)
        encrypt_btn.grid(row=2, column=0, pady=5)
        
        # Encrypted output
        output_frame = ttk.LabelFrame(main_frame, text="Encrypted Output", padding="10")
        output_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(output_frame, text="Encrypted Message:").grid(row=0, column=0, sticky=tk.W)
        self.encrypted_text = scrolledtext.ScrolledText(output_frame, height=3, width=60)
        self.encrypted_text.grid(row=1, column=0, columnspan=2, pady=5)
        
        # Decrypt section
        decrypt_frame = ttk.LabelFrame(main_frame, text="Decryption", padding="10")
        decrypt_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(decrypt_frame, text="Ciphertext to Decrypt:").grid(row=0, column=0, sticky=tk.W)
        self.ciphertext_entry = ttk.Entry(decrypt_frame, width=50)
        self.ciphertext_entry.grid(row=1, column=0, columnspan=2, pady=5)
        
        # Decrypt button
        decrypt_btn = ttk.Button(decrypt_frame, text="Decrypt", command=self.decrypt_message)
        decrypt_btn.grid(row=2, column=0, pady=5)
        
        # Copy encrypted button
        copy_btn = ttk.Button(decrypt_frame, text="Copy Encrypted to Decrypt", 
                             command=self.copy_to_decrypt)
        copy_btn.grid(row=2, column=1, pady=5, padx=5)
        
        # Decrypted output
        result_frame = ttk.LabelFrame(main_frame, text="Decrypted Output", padding="10")
        result_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(result_frame, text="Decrypted Text:").grid(row=0, column=0, sticky=tk.W)
        self.decrypted_text = scrolledtext.ScrolledText(result_frame, height=3, width=60)
        self.decrypted_text.grid(row=1, column=0, columnspan=2, pady=5)
        
        # Clear button
        clear_btn = ttk.Button(main_frame, text="Clear All", command=self.clear_all)
        clear_btn.grid(row=6, column=0, columnspan=2, pady=10)
    
    def validate_input(self, text: str) -> bool:
        """
        Validate input text
        
        Args:
            text: Input string to validate
            
        Returns:
            True if valid, False otherwise
        """
        if not text:
            messagebox.showerror("Error", "Input cannot be empty!")
            return False
        
        # Check if all characters are in the supported character set
        supported_chars = FF3.CHARSET
        invalid_chars = [char for char in text if char not in supported_chars]
        if invalid_chars:
            messagebox.showerror("Error", 
                f"Input contains unsupported characters: {', '.join(set(invalid_chars))}\n"
                f"Supported: a-z, A-Z, 0-9, and space")
            return False
        
        if len(text) < 2:
            messagebox.showerror("Error", "Input must be at least 2 characters long!")
            return False
        
        return True
    
    def get_cipher(self):
        """Get the FF3 cipher"""
        try:
            # Get key from entry
            key_str = self.key_entry.get()
            if len(key_str) != 16:
                messagebox.showerror("Error", "Key must be exactly 16 characters!")
                return None
            
            key = key_str.encode('utf-8')
            # Use default radix (63 for alphanumeric + space)
            return FF3(key)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to initialize cipher: {str(e)}")
            return None
    
    def encrypt_message(self):
        """Encrypt the plaintext message"""
        plaintext = self.plaintext_entry.get().strip()
        
        # Validate input
        if not self.validate_input(plaintext):
            return
        
        try:
            # Get cipher
            cipher = self.get_cipher()
            if cipher is None:
                return
            
            # Encrypt using FF3
            ciphertext = cipher.encrypt(plaintext, tweak=b'\x00' * 8)
            
            # Display result
            self.encrypted_text.delete(1.0, tk.END)
            self.encrypted_text.insert(1.0, ciphertext)
            
            messagebox.showinfo("Success", "Encryption completed successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def decrypt_message(self):
        """Decrypt the ciphertext message"""
        ciphertext = self.ciphertext_entry.get().strip()
        
        # Validate input
        if not self.validate_input(ciphertext):
            return
        
        try:
            # Get cipher
            cipher = self.get_cipher()
            if cipher is None:
                return
            
            # Decrypt using FF3
            plaintext = cipher.decrypt(ciphertext, tweak=b'\x00' * 8)
            
            # Display result
            self.decrypted_text.delete(1.0, tk.END)
            self.decrypted_text.insert(1.0, plaintext)
            
            messagebox.showinfo("Success", "Decryption completed successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def copy_to_decrypt(self):
        """Copy encrypted text to decrypt input field"""
        encrypted = self.encrypted_text.get(1.0, tk.END).strip()
        if encrypted:
            self.ciphertext_entry.delete(0, tk.END)
            self.ciphertext_entry.insert(0, encrypted)
            messagebox.showinfo("Success", "Encrypted text copied to decrypt field!")
        else:
            messagebox.showwarning("Warning", "No encrypted text to copy!")
    
    def clear_all(self):
        """Clear all input and output fields"""
        self.plaintext_entry.delete(0, tk.END)
        self.ciphertext_entry.delete(0, tk.END)
        self.encrypted_text.delete(1.0, tk.END)
        self.decrypted_text.delete(1.0, tk.END)


def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = FPESimulatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
