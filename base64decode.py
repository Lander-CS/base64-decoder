import base64 # Importing the base64 library for encoding and decoding data

encoded_data = "cGljb0NURntwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV9jOGY5MWQ2OH0=" # Base64 encoded string
decoded_data = base64.b64decode(encoded_data)  # Decoding the Base64 string
print("Decoded Data:", decoded_data.decode())  # Printing the decoded data