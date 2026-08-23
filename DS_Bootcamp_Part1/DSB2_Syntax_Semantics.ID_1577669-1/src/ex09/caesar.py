import sys

def encode(cipher, shift):
    result = ''
    for ch in cipher:
        if 1040 <= ord(ch) <= 1103:
            print("The script does not support your language yet.")
            return
        elif 97 <= ord(ch) <= 122:
            base = ord('a')
            result += chr(base + (ord(ch) - base + shift) % 26)
        else:
            result += ch

    print(result)

def decode(cipher, shift):
    result = ''
    for ch in cipher:
        if 1040 <= ord(ch) <= 1103:
            print("The script does not support your language yet.")
            return
        elif 97 <= ord(ch) <= 122:
            base = ord('a')
            result += chr(base + (ord(ch) - base - shift) % 26)
        else:
            result += ch

    print(result)

def main():
    if len(sys.argv) == 4:
        mode = sys.argv[1]
        cipher = sys.argv[2]
        shift = int(sys.argv[3])
        if mode == 'encode':
            encode(cipher, shift)
        elif mode == 'decode':
            decode(cipher, shift)
        else:
            print('this func does not exist. try:\nencode\ndecode')
    else:
        print("incorrect input! try:\npython3 caesar.py <mode> 'your text' <number>")

if __name__ == '__main__':
    main()
