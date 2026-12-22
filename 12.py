# Write a Python Program to Find Highest Least Common Multiple (LCM). 

def hcf(a,b):

    while b:
        a, b = b, a%b
    return a

def lcm(a,b):
    return (a*b)/hcf(a,b)

a = int(input('Enter first number: '))
b = int(input('Enter second number: '))
print(f'LCM of {a} and {b} is {lcm(a,b)}')