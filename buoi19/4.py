import base64

text = "Hello, Python!"
encoded_bytes = base64.b64encode(text.encode('utf-8'))
encoded_text = encoded_bytes.decode('utf-8')
print("Mã hóa Base64:", encoded_text)

decoded_bytes = base64.b64decode(encoded_text.encode('utf-8'))
decoded_text = decoded_bytes.decode('utf-8')
print("Giải mã Base64:", decoded_text)
text = "Hello, Python!"
key = 42  # Khóa bí mật

# Mã hóa XOR
encrypted_text = ""
for c in text:
    encrypted_text += chr(ord(c) ^ key)
print("Mã hóa XOR:", encrypted_text)

# Giải mã XOR
decrypted_text = ""
for c in encrypted_text:
    decrypted_text += chr(ord(c) ^ key)
print("Giải mã XOR:", decrypted_text)
