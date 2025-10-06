
def atbash(text): #function for encryption And decryption of the msg.
    result = []
    for ch in text:
        if 'A' <= ch <= 'Z':  # checks for uppercase letters
            result.append(chr(ord('Z') - (ord(ch) - ord('A'))))
        elif 'a' <= ch <= 'z':  # cheks for lowercase letters
            result.append(chr(ord('z') - (ord(ch) - ord('a'))))
        else:  # checks for characters
            result.append(ch)
    return ''.join(result)

def main():
    print("=== Atbash Cipher ===")
    text = input("Enter text to encrypt: ")

    encrypted = atbash(text)
    print("\nEncrypted Text:", encrypted)

    choice = input("\nDo you want to decrypt to verify? (y/n): ").strip().lower() # Asks the user to if wAnts to decrypt or not
    if choice == 'y': #if the user selects y meAns yes the program will decrypt the msg
        decrypted = atbash(encrypted) 
        print("Decrypted Text:", decrypted)

if __name__ == "__main__":
    main()
