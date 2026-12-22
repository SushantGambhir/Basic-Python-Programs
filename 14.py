# How can we manually convert a decimal number to binary, octal and hexadecimal?

def decimal_to_binary(n):

    binary=''

    while n:
        binary = str(n%2) + binary
        n//=2

    return '0b' + binary

def decimal_to_octal(n):

    octal=''

    while n:
        octal = str(n%8) + octal
        n//=8

    return '0o' + octal

def decimal_to_hexadecimal(n):

    hexa=''
    hexadecimal_value='0123456789ABCDEF'

    while n:
        hexa = str(hexadecimal_value[n%16]) + hexa
        n//=16

    return '0x' + hexa

n = int(input('Enter a number: '))

print(f'Binary: {decimal_to_binary(n)}')
print(f'Octal:{decimal_to_octal(n)}')
print(f'Hexadecimal: {decimal_to_hexadecimal(n)}')