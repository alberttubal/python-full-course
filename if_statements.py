# if = do something based on the condition if true
# else = do something else if false

#SYNTAX FOR IF ELSE STATEMENTS
'''
if condition:
    if-block;
else:
    else-block;
'''

#SYNTAX FOR ELIF STATEMENTS
'''
if if-condition:
    if-block
elif elif-condition1:
    elif-block1
elif elif-condition2:
    elif-block2
...
else:
    else-block
'''

age = int(input('Enter age: '))

if age <= 0:
    print(f'Your {age} yrs old, Not Born')
elif age > 18 and age < 100:
    print(f'Your {age} yrs old, Adult')
elif age < 18:
    print(f'Your {age} yrs old, Minor')
elif age >= 100:
    print(f'Your {age} yrs old, Immortal')
else:
    print(f'{age} is an invalid input')


response = str(input('Would you like some food? (Y/N)'))

if response == "Y":
    print(f'{response} means yes')
elif response == "N":
    print(f'{response} means no')
else: 
    print(f'{response} is an invalid input')


#TERNARY OPERATORS
#shortcut for if else statements
'''
value_if_true if condition else value_if_false
'''

