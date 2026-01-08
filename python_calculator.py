#EXCERCISE 2 PYTHON CALCULATOR

operator = input('Enter an operator: (+) (-) (x) (/): ')
num1 = float(input('Enter the first number: '))
num2 = float(input('Enter the first number: '))


def operation(a, b, op):
    if op == '+':
        result = a + b
    if op == '-':
        result = a - b
    if op == '*':
        result = a * b
    if op == '/':
        result = a / b
    return result

if operator == '+':
    print(f'{num1} {operator} {num2}')
    print(f'Sum of {num1} and {num2} is {operation(num1, num2, '+')}')
