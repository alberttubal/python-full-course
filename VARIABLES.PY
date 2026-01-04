# VARIABLES = a container for a value 
    #variables include (string, integer, float, boolean)

#STRINGS
my_name = 'Deanne'
food  = 'chicken'
email = 'tubal.deanne@gmail.com'

print(f' Hello {my_name}')
print(f'do you like {food}' )
print(f'your email is {email}')

#INTEGER
age = 21
girldfriend = 3
son = 0

print(f'You are {age} years old')
print(f'You have {girldfriend} girfriends right')
print(f'you have {son} sons?')

#FLOAT
price = 120.99
gpa = 1.75
height = 5.20

print(f'the price of your t shirt is {price}')
print(f'your grade in FDS is {gpa}')
print(f'your height is {height}')

#BOOLEAN
is_student = False
is_employed = True
is_maried  = True

if is_student:
    print(f'are you a student {is_student}')
else:
    print(f'you are not')

if is_employed:
    print(f'are you unemployed {is_employed}')
else:
    print(f'you are not unemployed')

if is_maried:
    print(f'are you married {is_maried}')
else:
    print(f'you are married')

#==================================================
#CONSTANTS
'''
    Use capital letters when naming a variable to treat 
    it as constant
    '''
# By convention, Python uses a variable whose name 
# contains all capital letters to define a constant.
FILE_SIZE_LIMIT = 2000
print(FILE_SIZE_LIMIT)