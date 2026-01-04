#TYPECASTING = is the process of converting a variable from one datatype to another
    #str(), int(), float(), bool()


name = "Deanne"
age = 21
gender = 'male'
gpa = 1.75

first_name = bool(name)
years = str(age)

print(f'{type(age)}')
print(f'years {type(years)}')
print(f'convert {type(first_name)}')


#INPUT = input() a function that prompts the user to enter data
    #return the entered data as a strings

name = input('what is your name: ')
age = input('what is your age: ')
print(f'your name is {name}')
print(f'your age is {age}')


"""
EXCERCISE 1
    LENGHT OF A RECTANGLE CALCULATOR
"""

lenght = float(input('enter the length: '))
width = float(input('enter the width: '))

area = lenght * width

print(f'area is : {area}')

"""
EXCERCISE 2
    SHOPPING CART PROGRAM
"""

item = input('enter item: ')
price = float(input('enter price: '))
quantity = int(input('enter how many: '))

bill = quantity * price

print(f'your total bill is {bill}')

"""
EXCERCISE 3
    MADLAB
"""

adjective1 = input('enter adjective')
adjective2 = input('enter adjective')
noun1 = input('enter a noun')
noun2 = input('enter noun2')

print(f'I saw {noun1}, \nand he was {adjective1} \nthen i saw {noun2} \ndoing {adjective2}')
