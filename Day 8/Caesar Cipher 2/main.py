alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))


alphabet_length = len(alphabet)
# TODO-1: Create a function called 'decrypt()' that takes 'original_text' and 'shift_amount' as inputs.
def decrypt(cipher_text, shift_amount):
    original_text = ""
    for letter in cipher_text:
        # TODO-2: Inside the 'decrypt()' function, shift each letter of the 'original_text' *backwards* in the alphabet
        backward_position = alphabet.index(letter) - shift_amount
        backward_position %= alphabet_length
        original_text += alphabet[backward_position]

    #TODO  by the shift amount and print the decrypted text.
    print(f"Here is the decoded result: {original_text}")

def encrypt(original_text, shift_amount):
    cipher_text = ""
    for letter in original_text:
        shifted_position = alphabet.index(letter) + shift_amount
        shifted_position %= alphabet_length
        cipher_text += alphabet[shifted_position]
    print(f"Here is the encoded result: {cipher_text}")

# TODO-3: Combine the 'encrypt()' and 'decrypt()' functions into one function called 'caesar()'.
#  Use the value of the user chosen 'direction' variable to determine which functionality to use.
def caesar(text_to_encode_or_decode, shift_amount, direction_to_work):
    if direction_to_work == "encode":
        encrypt(original_text=text_to_encode_or_decode, shift_amount=shift_amount)
    elif direction_to_work == "decode":
        decrypt(cipher_text=text_to_encode_or_decode, shift_amount=shift_amount)
    else:
        print("You made an unknown choice!!")


caesar(text_to_encode_or_decode=text, shift_amount=shift, direction_to_work=direction)

# def caesar(original_text, shift_amount, encode_or_decode):
#     output_text = ""
#     for letter in original_text:
#
#         if encode_or_decode == "decode":
#             shift_amount *= -1
#
#         shifted_position = alphabet.index(letter) + shift_amount
#         shifted_position %= len(alphabet)
#         output_text += alphabet[shifted_position]
#     print(f"Here is the {encode_or_decode}d result: {output_text}")
