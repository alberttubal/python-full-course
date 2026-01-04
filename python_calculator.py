#EXCERCISE 2 PYTHON CALCULATOR

operator = input('Enter an operator: (+) (-) (x) (/): ')
num1 = float(input('Enter the first number: '))
num2 = float(input('Enter the first number: '))

addition = round(num1 + num2, 2)
subtraction = round(num1 - num2, 2)
multiplication = round(num1 * num2, 2)
division = round(num1 / num2, 2)

if operator == '+':
    print(f'{num1} {operator} {num2}')
    print(f'Sum of {num1} and {num2} is {addition}')
elif operator == '-':
   print(f'{num1} {operator} {num2}')
   print(f'Subtrahend of {num1} and {num2} is {subtraction}')
elif operator == 'x':
    print(f'{num1} {operator} {num2}')
    print(f'Multiple of {num1} and {num2} is {multiplication}')
elif operator == '/':
    print(f'{num1} {operator} {num2}')
    print(f'Divisor of {num1} and {num2} is {division}')
else:
    print(f'{operator} is not a valid operator ')