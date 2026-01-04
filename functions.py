#FUNCTIONS = named code block that executes or returns a value
#       In short a reusable code block

'SYNTAX'
# def name():
#       code block;

#Calling a function:
#    name()              without arguments
#For example a function


#NOTE
# PYTHON has a syntax where functions positional first followed keyword
#           def function_name(positional_arguments, keyword arguments)
#     example:  def greet(3,34, name = 'deanne')
def greet():
    print('Good evening!!!')
    print('======================================')

greet()

def greet(name):
    print(f'Good evening {name}')
    print('=====================================')

greet('Deanne')

#pass by value
full_name = 'deanne cleric tubal'
def greet(name):
    print(f'Good evening Mr. {name}')

greet(full_name.title())  


def say_hello(name):
    return f'Hello {name}'

print(say_hello(full_name))


#Note: wrong number of arguments raises TypeError
def addition(a, b, c):
    return a + b + c

print(addition(2,4,6))


def multiplication(a ,b):
    return f'{a} * {b} = {a*b}'

print(multiplication(2,5))

#=============================================================
#   DEFAULT ARGUMENTS
#=============================================================
def power(x, exponent=3):
    print('Default Value of exponent is 3')
    return f'{x} ** {exponent} = {x ** exponent}'
    
print(power(2))
print(power(2, exponent = 2))

def greetings(n, message = 'Gwapo'):
    print('Greetings===================')
    return f'{n} {message}'

print(greetings('Deanne', message='Chicks Magnet'))


#VARIABLE LENGTH ARGUMENTS
#       *args    = collects positional arguments
#       **kwargs = collects keyword arguments




###################################################################
#                    EXERCISES
###################################################################
#CALCULATOR WITH ERROR HADNLING

def calculate(op, a, b):
    print('=====================================')
    if a == "":
        print('Parameter is empty.')
    try:
        num_1 = float(a) or int(a)
    except ValueError:
        print('Input must be a number.')

    if b == "":
        print('Parameter is empty.')
    try:
        num_2 = float(b)
    except ValueError:
        print('Input must be a number.')

    if op == "":
        print('Parameter is empty.')
    elif op == 'div':
        if b == 0:
            print('ZeroDivisionError')
        else:
            return print(f'{a} / {b} = {a/b:.3f}')
    elif op == "add":
        return print(f'{a} + {b} = {a+b:.3f}')
    elif op == 'sub':
        return print(f'{a} - {b} = {a-b:.3f}')
    elif op == 'mul':
        return print(f'{a} * {b} = {a * b:.3f}')
        
    else:
        print('Invalid Operation.')
        
calculate("add", 4, 6)
calculate('mul', 3, 6)
calculate('div', 4, 5)
calculate('sub', 78, 99)


#TEXT UTILITIES MODULE

def count_vowels(text):
    """
    Docstring for count_vowels
    
    :param text: Counts Vowels in the text.
    """
    print('===========================')
    print('       VOWEL COUNTER       ')
    print('===========================')

    count_vowels = 0
    for i in text.lower():
        if i in "aeiou":
            count_vowels += 1
    
    print(f'{text}: {count_vowels}')


count_vowels('Hello Good Morning ')

#PERSONALIZED GREETINGS

def greetings(name = 'user', greeting = 'Hello'):
    """
    GOAL:
    Write a function that greets a user with their name 
    and optionally includes a custom greeting message.

    Requirements:
    The function should accept two parameters:
    name: The name of the user (mandatory).
    greeting: A custom greeting message (optional). 
    If not provided, use the default greeting "Hello".
    """
    print('=======GREETINGS====================')
    print(f'{greeting.title()} {name.title()}!!!')

greetings('deanne cleric')

greetings('DEANNE CLERIC', 'GWAPO')

greetings('deanne cleric tubal', greeting = 'masterbater')

#===========================================================
#PRODUCT PRICE CALCULATOR
def ProductPriceCalculator(price, discount = 0):
    '''
    GOAL
    Write a function to calculate the price of a product after 
    applying a discount. The discount is optional and defaults 
    to 0 (no discount).

    Requirements:
    The function should accept two parameters:
    price: The original price of the product (mandatory).
    discount: The discount percentage (optional). 
    If not provided, assume no discount (0%).
    The function should return the final price after 
    applying the discount.
    '''
    price_discount = discount / 1
    discounted_price = price - (price * (price_discount/100))
    print('=====================================================')
    return f'Price: {price:.2f} \n\
Discount: {price_discount}% \
            \nDiscounted Price: {discounted_price:.3f}'

print(ProductPriceCalculator(12, 0))

print(ProductPriceCalculator(9943, discount=12))

print(ProductPriceCalculator(100, discount = 50))



#DISPLAY STUDENT INFORMATION

def student_info(name, age, course = 'General Studies'):
    '''
    GOAL
    Write a function that displays a student's information, 
    including their name, age, and an optional course they 
    are enrolled in. The course should default to 
    "General Studies" if not specified.

    Requirements:
    The function should accept three parameters:
    name: The name of the student (mandatory).
    age: The age of the student (mandatory).
    course: The course they are enrolled in (optional). 
    Defaults to "General Studies".
    The function should print a summary of the student's information
    '''
    print('==========================================')
    print('          STUDENT INFORMATION             ')
    print(f'Name: {name.title()} \nAge: {age} yrs old \nCourse: {course.title()}')
    print('==========================================')


student_info('deanne cleric tubal', 22)
student_info('DEANNE CLERIC TUBAL', 21, 'COMPUTER SCIENCE')


