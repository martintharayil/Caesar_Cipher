alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
            'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
            'u', 'v', 'w', 'x', 'y', 'z']

# dir=input("Type 'encode' to encrypt or 'decode to decrypt' :\n  ").lower()
# txt=input("Type your message :\n  ").lower()
# shift=int(input("Type the shift number:\n  "))

# def encrypt(o_t,s_a):
#     cipher=""
#
#     for letter in o_t:
#         s_p=alphabet.index(letter) + s_a
#         s_p%=len(alphabet)
#         cipher += alphabet[s_p]
#
#     print(f"here is the encoded result : {cipher}")
#
#
#
#
# def decrypt(o_t,s_a):
#     cipher_d=""
#
#     for letter in o_t:
#         s_p=alphabet.index(letter) - s_a
#         s_p%=len(alphabet)
#         cipher_d += alphabet[s_p]
#
#     print(f"here is your decoded result : {cipher_d} ")

# def caesar (o_t, s_a, encode_or_decode):
#     cipher_d = ""
#
#     for letter in o_t:
#
#         if encode_or_decode == "decode":
#             s_a *= -1
#
#
#         s_p = alphabet.index(letter) - s_a
#         s_p %= len(alphabet)
#         cipher_d += alphabet[s_p]
#
#     print(f"here is your {encode_or_decode}d result : {cipher_d} ")


def caesar(o_t, s_a, encode_or_decode):
    cipher_d = ""

    if encode_or_decode == "decode":
        s_a *= -1

    for letter in o_t:
        if letter in alphabet:
            s_p = alphabet.index(letter) + s_a
            s_p %= len(alphabet)
            cipher_d += alphabet[s_p]
        else:
            cipher_d += letter

    print(f"Here is your {encode_or_decode}d result: {cipher_d}")

restart = True

while restart:
    dir = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    txt = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    shift = shift % len(alphabet)

    caesar(o_t=txt, s_a=shift, encode_or_decode=dir)

    result = input("Type 'yes' if you want to go again. Otherwise, type 'no':\n").lower()

    if result == "no":
        restart = False
        print("Goodbye!")








# caesar(o_t=txt,s_a= shift,encode_or_decode= dir)







# decrypt(o_t=txt, s_a=shift )
# encrypt(o_t=txt,s_a=shift)







