# Write a Python Program to Find Highest Common Factor (HCF) / Greatest Common Divisor (GCD). 

def hcf(a,b):

    while b:
        a, b = b, a%b
    return a

a = int(input('Enter first number: '))
b = int(input('Enter second number: '))
print(f'HCF of {a} and {b} is {hcf(a,b)}')