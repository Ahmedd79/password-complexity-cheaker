def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():
            shift_value = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_value + (shift if mode == 'encrypt' else -shift)) % 26 + shift_value)
        else:
            result += char
    return result


text = input("Enter your text: ")
shift = int(input("Enter the shift value: "))
mode = input("Do you want to encrypt or decrypt? (enter 'encrypt' or 'decrypt'): ").lower()

result = caesar_cipher(text, shift, mode)
print(f"The {mode}ed text is: {result}")
