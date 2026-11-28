#!/usr/bin/env python3
"""
DATA ENCRYPTION AND DECRYPTION TOOL
Cybersecurity Project 2
Implements multiple encryption algorithms (Caesar, Base64, XOR, Substitution)
"""

import base64
import os
from collections import defaultdict

class EncryptionTool:
    """Main encryption tool with multiple algorithms"""
    
    @staticmethod
    def caesar_cipher(text, shift=3, decrypt=False):
        """Caesar cipher - simple shift cipher"""
        if decrypt:
            shift = -shift
        
        result = []
        for char in text:
            if char.isalpha():
                # Handle uppercase
                if char.isupper():
                    result.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
                # Handle lowercase
                else:
                    result.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
            else:
                # Keep non-alphabetic characters unchanged
                result.append(char)
        
        return ''.join(result)
    
    @staticmethod
    def base64_encode(text):
        """Base64 encoding"""
        try:
            return base64.b64encode(text.encode()).decode()
        except Exception as e:
            return f"Error: {str(e)}"
    
    @staticmethod
    def base64_decode(text):
        """Base64 decoding"""
        try:
            return base64.b64decode(text.encode()).decode()
        except Exception as e:
            return f"Error: Invalid base64 string"
    
    @staticmethod
    def xor_cipher(text, key='SECRET', decrypt=False):
        """XOR cipher encryption/decryption"""
        result = []
        key_index = 0
        
        for char in text:
            # XOR each character with key character
            xor_value = ord(char) ^ ord(key[key_index % len(key)])
            # Convert to hex for encryption, back to char for decryption
            result.append(chr(xor_value))
            key_index += 1
        
        return ''.join(result)
    
    @staticmethod
    def substitution_cipher(text, key=None, decrypt=False):
        """Simple substitution cipher"""
        alphabet = 'abcdefghijklmnopqrstuvwxyz'
        
        if key is None:
            key = 'qwertyuiopasdfghjklzxcvbnm'  # Default substitution
        
        if len(key) < 26:
            key = (key * 3)[:26]  # Pad key if too short
        
        if decrypt:
            # Reverse mapping for decryption
            mapping = {key[i]: alphabet[i] for i in range(26)}
        else:
            # Create mapping for encryption
            mapping = {alphabet[i]: key[i] for i in range(26)}
        
        result = []
        for char in text:
            if char.lower() in mapping:
                new_char = mapping[char.lower()]
                result.append(new_char.upper() if char.isupper() else new_char)
            else:
                result.append(char)
        
        return ''.join(result)
    
    @staticmethod
    def atbash_cipher(text):
        """Atbash cipher - reverse alphabet substitution"""
        result = []
        for char in text:
            if char.isalpha():
                if char.isupper():
                    result.append(chr(ord('Z') - (ord(char) - ord('A'))))
                else:
                    result.append(chr(ord('z') - (ord(char) - ord('a'))))
            else:
                result.append(char)
        return ''.join(result)


def print_menu():
    """Display main menu"""
    print("\n" + "="*60)
    print("DATA ENCRYPTION AND DECRYPTION TOOL")
    print("="*60)
    print("\nSelect Encryption Algorithm:")
    print("  1. Caesar Cipher (Shift Cipher)")
    print("  2. Base64 Encoding/Decoding")
    print("  3. XOR Cipher")
    print("  4. Substitution Cipher")
    print("  5. Atbash Cipher")
    print("  6. Exit")
    print("-"*60)


def caesar_menu():
    """Caesar cipher menu"""
    print("\n--- CAESAR CIPHER ---")
    text = input("Enter text to encrypt: ")
    shift = input("Enter shift value (1-25, default=3): ")
    
    try:
        shift = int(shift) if shift else 3
        if not 1 <= shift <= 25:
            print("Shift must be 1-25")
            return
    except:
        shift = 3
    
    encrypted = EncryptionTool.caesar_cipher(text, shift)
    decrypted = EncryptionTool.caesar_cipher(encrypted, shift, decrypt=True)
    
    print("\n" + "-"*60)
    print(f"Original Text:  {text}")
    print(f"Shift Value:    {shift}")
    print(f"Encrypted:      {encrypted}")
    print(f"Decrypted:      {decrypted}")
    print("-"*60)
    
    # Save option
    save = input("\nSave to file? (y/n): ").lower()
    if save == 'y':
        filename = f"caesar_shift{shift}_{text[:10]}.txt"
        with open(filename, 'w') as f:
            f.write(f"Original: {text}\n")
            f.write(f"Encrypted: {encrypted}\n")
            f.write(f"Shift: {shift}\n")
        print(f"Saved to {filename}")


def base64_menu():
    """Base64 menu"""
    print("\n--- BASE64 ENCODING/DECODING ---")
    choice = input("Encode (e) or Decode (d)? ").lower()
    text = input("Enter text: ")
    
    if choice == 'e':
        result = EncryptionTool.base64_encode(text)
        operation = "Encoded"
    else:
        result = EncryptionTool.base64_decode(text)
        operation = "Decoded"
    
    print("\n" + "-"*60)
    print(f"Original:    {text}")
    print(f"{operation}:  {result}")
    print("-"*60)
    
    # Save option
    save = input("\nSave to file? (y/n): ").lower()
    if save == 'y':
        filename = f"base64_{operation.lower()}.txt"
        with open(filename, 'w') as f:
            f.write(f"Operation: {operation}\n")
            f.write(f"Original: {text}\n")
            f.write(f"Result: {result}\n")
        print(f"Saved to {filename}")


def xor_menu():
    """XOR cipher menu"""
    print("\n--- XOR CIPHER ---")
    text = input("Enter text to encrypt: ")
    key = input("Enter encryption key (default='SECRET'): ") or 'SECRET'
    
    encrypted_hex = ''.join(f'{ord(c) ^ ord(key[i % len(key)]):02x}' for i, c in enumerate(text))
    # For display, we'll show the XOR result
    encrypted = EncryptionTool.xor_cipher(text, key)
    decrypted = EncryptionTool.xor_cipher(encrypted, key)
    
    print("\n" + "-"*60)
    print(f"Original Text:  {text}")
    print(f"Key:            {key}")
    print(f"Encrypted:      {encrypted}")
    print(f"Encrypted(Hex): {encrypted_hex}")
    print(f"Decrypted:      {decrypted}")
    print("-"*60)
    
    # Save option
    save = input("\nSave to file? (y/n): ").lower()
    if save == 'y':
        filename = f"xor_encrypted.txt"
        with open(filename, 'w') as f:
            f.write(f"Original: {text}\n")
            f.write(f"Key: {key}\n")
            f.write(f"Encrypted: {encrypted}\n")
            f.write(f"Encrypted (Hex): {encrypted_hex}\n")
        print(f"Saved to {filename}")


def substitution_menu():
    """Substitution cipher menu"""
    print("\n--- SUBSTITUTION CIPHER ---")
    choice = input("Encrypt (e) or Decrypt (d)? ").lower()
    text = input("Enter text: ")
    custom_key = input("Use custom key? (y/n, default alphabet order): ").lower() == 'y'
    
    if custom_key:
        key = input("Enter 26-letter substitution key: ")[:26]
    else:
        key = None
    
    if choice == 'e':
        result = EncryptionTool.substitution_cipher(text, key, decrypt=False)
        operation = "Encrypted"
    else:
        result = EncryptionTool.substitution_cipher(text, key, decrypt=True)
        operation = "Decrypted"
    
    print("\n" + "-"*60)
    print(f"Original:    {text}")
    print(f"{operation}:   {result}")
    print("-"*60)
    
    # Save option
    save = input("\nSave to file? (y/n): ").lower()
    if save == 'y':
        filename = f"substitution_{operation.lower()}.txt"
        with open(filename, 'w') as f:
            f.write(f"Operation: {operation}\n")
            f.write(f"Original: {text}\n")
            f.write(f"Result: {result}\n")
        print(f"Saved to {filename}")


def atbash_menu():
    """Atbash cipher menu"""
    print("\n--- ATBASH CIPHER ---")
    text = input("Enter text (Atbash works both ways): ")
    result = EncryptionTool.atbash_cipher(text)
    reverse = EncryptionTool.atbash_cipher(result)
    
    print("\n" + "-"*60)
    print(f"Original:  {text}")
    print(f"Encrypted: {result}")
    print(f"Decrypted: {reverse}")
    print("-"*60)
    
    # Save option
    save = input("\nSave to file? (y/n): ").lower()
    if save == 'y':
        filename = f"atbash_encrypted.txt"
        with open(filename, 'w') as f:
            f.write(f"Original: {text}\n")
            f.write(f"Encrypted: {result}\n")
        print(f"Saved to {filename}")


def main():
    """Main program loop"""
    print("\n" + "="*60)
    print("WELCOME TO ENCRYPTION TOOL")
    print("Cybersecurity Project 2")
    print("="*60)
    
    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            caesar_menu()
        elif choice == '2':
            base64_menu()
        elif choice == '3':
            xor_menu()
        elif choice == '4':
            substitution_menu()
        elif choice == '5':
            atbash_menu()
        elif choice == '6':
            print("\nThank you for using the Encryption Tool!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
