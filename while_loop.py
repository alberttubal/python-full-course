#WHILE LOOPS = ITERATES AS ALONG AS THE CONDITION IS TRUE

'CONTROL STATEMENTS'

# break    = stops the iteration immediately if a condition is true
# continue = skips the rest of the current iteration and moves to the next
# pass     = does nothing (acts as a placeholder)
# else     = runs if the loop completes normally without encountering break

'SYNTAX FOR WHILE LOOPS'

# while condition:
     # validation (check input: empty, type, logical rules)
     # control statements (break, continue, pass)
     # code block (runs while condition is True)

# else:
     # optional else block (runs if loop finishes without break)

''''
SAMPLE CODE
while True:
    raw = input("Enter a positive number (0 to quit): ").strip()

    # validation                                   CHECK IF EMPTY
    if raw == "":  
        print("Empty input, try again!")
        continue
    try:                                           CHECK TYPE
        num = int(raw)
    except ValueError:
        print("Invalid input, must be a number!")
        continue
    if num < 0:                                    CHECK LOGIC
        print("Number must be positive!")
        continue

    # control statements
    if num == 0:
        break   # exit loop

    # code block
    print(f"You entered {num}, squared is {num**2}")

else:
    print("Loop finished without break")

'''

print('===============================')
name = input('Enter your name: ')



while name == '':
    print(f'Name is empty: {name} ')
    print('Please enter your name!')
    name = input('Enter your name: ')
    print('===============================')

print(f'Welcome {name.capitalize()}')



#|=======================================================|
print('#################################')
age = int(input('Enter your age: '))

while age <= 0:
    print('#################################')
    print(f'Your age {age} is invalid')
    age = int(input('Enter your age: '))

print(f'Hi {name.capitalize()} you are {age} years old.')
#|=======================================================|

#|=======================================================|
print('|||||||||||||||||||||||||||||||||||||||||||||||')
food = input('Enter your favourite food: ')

while food == '':
    print('You did not enter your food.')
    food = input('Enter your favourite food: ')
    print('|||||||||||||||||||||||||||||||||||||||||||||||')

print(f'Hi {name.capitalize()}')
print(f'You are {age} years old.')
print(f'Your favourite food is {food.upper()}')
#|======================================================|

print(f'You entered {name.capitalize()}, {age} years old and {food.capitalize()}')



#|=======================================================|
print(':::::::::::::::::::::::::::::::::::::::::::::')

number = int(input('Enter number from 1 - 10: '))

while number < 1 or number > 10:
    print(f'The number {number} you entered is invalid.')
    print('Please try again.')
    number = int(input('Enter number from 1 - 10: '))

print(f'You entered {number}.')
#|=========
# 
# ================================================|


#============================================================
#               EXCERCISES
#============================================================
#Exercise 1: Sum of Positive Numbers
'''
Write a Python program that continuously asks the user to input 
numbers until they enter a negative number. The program should 
then print the sum of all the positive numbers entered.

Requirements:
Use a while loop to keep asking for input.
If the user enters a negative number, the loop 
should stop and print the sum of the positive numbers entered.
The program should handle invalid input (e.g., non-numeric 
values) by prompting the user to try again.
'''
numbers = []
total = 0

num = int(input('Enter numbers: '))

while num > 0:
    print('Enter another number: ')
    num = int(input('Enter numbers: '))
    numbers.append(num)
    total += num


print(f'You entered {numbers}')
print(f'The sum of the numbers you entered is: {total}')



#improved version
print('===========================================')
digit = []
total_digit = 0

while True:
    dig = int(input('Enter number: '))

    if dig < 0:
        break

    digit.append(dig)
    total_digit += dig

print(f'You entered digits {digit}')
print(f'Sum of numbers entered is: {total_digit}')


######################################################################
#Exercise 2 COUNT DOWN TIMER
'''
Write a Python program that counts down from a specified number 
and prints each number on a new line. The countdown should stop 
at 0 and print "Time's up!" when the countdown finishes.

Requirements:
The program should ask the user for a starting number and use 
a while loop to print each number.

The loop should stop when the countdown reaches 0 and print 
"Time's up!".
'''

print('=================================================')

start = int(input('Enter a starting number: '))

while True: 
    print(f'Timer: {start}')
    start -= 1

    if start == 0:
        print('Times Up!!!')
        break
print('=================================================')


#IMPROVED VERSION

while True:
    start = input('Enter a starting number: ')
    
    if start == "":
        print('Input cannot be empty.')
        continue
    
    try:
        time = int(start)
    except ValueError:
        print('Input should be a number!')
        continue

    if time <= 0:
        print(f'Input cannot be negative: {time}')
        continue

    while time > 0:
        print(f'Timer: {time}')
        time -= 1
        if time == 0:
            print('Times Up!!!')
            break
    
    break
print('=================================================')
########################################################################


#EXCERCISE 3 GUESS THE NUMBER
'''
Write a Python program that generates a random number between 
1 and 100 and asks the user to guess the number. The program 
should keep prompting the user for guesses until the correct 
number is guessed. It should give the user hints whether the 
guess is too high or too low.

Requirements:
Use the random.randint() function to generate a random number 
between 1 and 100.
Use a while loop to repeatedly ask for the user's guess.
Provide feedback whether the guess is too high or too low.
Exit the loop when the correct number is guessed and 
congratulate the user.
'''

import random as ran

random_number = ran.randint(0, 10)
print('====================================================')
while True:
    print('Guess the number (between 0 - 10)')
    guess = int(input('Enter your guess number: '))

    if guess < random_number:
        print(f'{guess} is too low!!! Try Again!!!')
        print('Go Higher!!!')
    if guess > random_number:
        print(f'{guess} is too high!!! Try Again!!!')
        print('Go Lower!!!')
    if guess == random_number:
        print(f"Congratulations!!! You've guess the number correctly")
        print(f'The random number is {random_number} and your guess is {guess}')
        print('====================================================')
        break

########################################################################

# COMPOUND INTEREST CALCULATOR 
'''
Build a Python program that calculates compound 
interest using a while loop. The program will take 
inputs for the principal amount, interest rate, and 
number of years. The calculation should loop year by 
year to show the growth of the investment.
'''

print('===========================================================')

#PRINCIPAL
principal = float(input('Enter your initial investment: $'))

while True:
    if principal <= 0:
        print(f'Your initial investment ${principal:.2f} is invalid.')
        print('Please try again!!')
        principal = float(input('Enter your initial investment: $'))

    else: 
        print(f'Your initial investment is ${principal:.2f}')
        break

#INTEREST RATE
interest_rate = float(input('Enter interest rate annually: '))

while True:
    if interest_rate <= 0:
        print(f'Interest rate of {interest_rate} is invalid.')
        print('Please try again!!')
        interest_rate = float(input('Enter interest rate annually: '))

    else: 
        print(f'The interest rate is {interest_rate}%')
        break


#YEARS
years = float(input('Enter the duration in years: '))
while True:
    if years <= 0:
        print(f'Duration {years} yrs is invalid')
        print('Please try again!!')
        years = float(input('Enter the duration in years: '))

    else:
        print(f'The duration is {years} years.')
        break

initial_year = 1

while initial_year <= years:
    amount = principal * pow(1 + (interest_rate / 100), initial_year)
    print(f'The amount in {years} is: {amount:.3f}')
    initial_year += 1
print('===========================================================')


#================================================================================
#                  WITH VALIDATION
#================================================================================

#Write a while loop program that repeatedly asks the user 
# for positive integers, validates input, collects valid 
# numbers, and prints summary statistics when the user quits.


"""
Requirements
Prompt: "Enter a positive integer (or 'done' to finish): ".

Validation: 
handle empty input, non‑integers, and non‑positive 
numbers. Use continue to skip invalid entries.

Control: 
user types 'done' to stop (case insensitive). 
Use break for the sentinel.

Collect valid integers in a list. After loop ends, print 
count, sum, min, max, and average (average with 2 decimals). 
If no valid numbers were entered, print "No numbers entered.".
"""

numbers = []

while True:
    user_input = input('Enter a  positive integer: Done to quit ').strip()

    if user_input == "":
        print("Input is empty.")
        continue

    if user_input.upper() == "DONE":
        print('Exit')
        break
    
    try:
        number = int(user_input)
    except ValueError:
        print('Invalid input, should be an integer')
        continue

    if number < 0:
        print('Invalid input, enter positive integer')
        continue
    
    print(f'You entered {number}')
    numbers.append(number)

if len(numbers) == 0:
    print('No numbers entered')
else:
    count = len(numbers)
    total = sum(numbers)
    minimum = min(numbers)
    maximun = max(numbers)
    average = total / len(numbers)

    print('=================================')
    print(f'Count: {count:.2f}')
    print(f'Sum: {total:.2f}')
    print(f'Minimum: {minimum:.2f}')
    print(f'Maximum: {maximun:.2f}')
    print(f'Average: {average:.2f}')
    print('=================================')
