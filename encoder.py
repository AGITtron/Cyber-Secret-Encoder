#Cyber-Secret Encoder
def encode_message(text):
    reversed_text = text[::-1]
    secret_code = "xyz" + reversed_text + "abc"
    return secret_code

def decode_message(cipher_text):
    removed_junk = cipher_text[3:-3]
    original_text = removed_junk[::-1]
    return original_text

print(" Welcome to Cyber-Secret Encoder ")

while True:

    choice = input("\n[1] Encode  [2] Decode  [3] Exit: ")

    if choice == '1':

        msg = input("Write your secret message: ")
        result = encode_message(msg)
        print(f"Encrypted Code: {result}")

    elif choice == '2':

        code = input("Enter the secret code to decode: ")
        result = decode_message(code)
        print(f"Real Message: {result}")

    elif choice == '3':
        print("System Closed. Stay Safe!")
        break
    else:
        print("Wrong Input! Please press 1, 2, or 3.")