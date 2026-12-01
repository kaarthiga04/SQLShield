from encryption import encrypt_data, decrypt_data

original = "My confidential information"

encrypted = encrypt_data(original)
decrypted = decrypt_data(encrypted)

print("Original:", original)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)

if original == decrypted:
    print("\nAES-256 encryption test successful!")
else:
    print("\nEncryption test failed!")