# for git test

from power import power

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return 'Error: Division by zero!'
    return x / y

if __name__ == '__main__':
    num1 = float(input('Input 1st number : '))
    num2 = float(input('Input 2nd number : '))

    print(f'{num1} + {num2} = {add(num1, num2)}')

    print(f'{num1} ** {num2} = {power(num1, num2)}')



