alphabet = "abcdefghijklmnopqrstuvwxyz"
range_letters = len(alphabet)
letter_to_index = dict(zip(alphabet, range(len(alphabet))))
index_to_letter = dict(zip(range(len(alphabet)), alphabet))

def encrypt(message, key):
    encrypted = ""
    i = 0
    for letter in message:
        if letter in alphabet: 
            number = (letter_to_index[letter] + letter_to_index[key[i % len(key)]]) % range_letters
            encrypted += index_to_letter[number]
            i += 1
        else:
            encrypted += letter  
    return encrypted

def decrypt(cipher, key):
    decrypted = ""
    i = 0
    for letter in cipher:
        if letter in alphabet:
            number = (letter_to_index[letter] - letter_to_index[key[i % len(key)]]) % range_letters
            decrypted += index_to_letter[number]
            i += 1
        else:
            decrypted += letter
    return decrypted

def main():
    user_key = input("Give the key: ").lower()
    user_input = int(input("Choose 1 for encryption and 2 for decryption: "))
    if user_input == 1:
        user_message = input("Give the message to be encrypted: ").lower()
        encrypted_message = encrypt(user_message, user_key)
        print("Encrypted:", encrypted_message)
    else:
        user_cipher = input("Give the cipher to be decrypted: ").lower()
        decrypted_message = decrypt(user_cipher, user_key)
        print("Decrypted:", decrypted_message)

main()
