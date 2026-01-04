# for loops = excutes a block of code a fix number of times

'CONTROL STATEMENTS'
# break    = stops the iteration immediately if a condition is true
# continue = skips the rest of the current iteration and moves to the next
# pass     = does nothing (acts as a placeholder)
# else     = runs if the loop completes normally without encountering break

#       (start, end, step)

'SYNTAX FOR FOR LOOPS'
# for variable in iterable:
     # validation (check input: empty, type, logical rules)
     # control statements (break, continue, pass)
     # code block (runs once for each item in the iterable)

# else:
     # optional else block (runs if loop finishes without break)


#SAMPLE CODE

inputs = ["", "abc", "-5", "3", "0", "7"]

for raw in inputs:
    raw = raw.strip()

    # validation
    if raw == "":
        print("Empty input, try again!")
        continue
    try:
        num = int(raw)
    except ValueError:
        print("Invalid input, must be a number!")
        continue
    if num < 0:
        print("Number must be positive!")
        continue

    # control statements
    if num == 0:
        break   # exit loop

    # code block
    print(f"You entered {num}, squared is {num**2}")

else:
    print("Loop finished without break")


#COUNT TO 10
for i in range(1, 10):
    print(i)
print('================')

#COUNT TO 10 REVERSED
for i in reversed(range(1, 10)):
    print(i)
print('================')


#STEP 
for i in reversed(range(1, 10, 2)):
    print(i)
print('================')


#credit card
print('================')
credit_card = '1234-3455-7809-9866' #only in string
print(f'credit card: {credit_card}')
for _ in credit_card:
    print(_)
print('================')


#continue key word
print('================')
for i in range(1, 10):
    if i == 5:
        continue
    print(f'continue {i}')
print('================')



#===============================================================
#                   EXCERCISES
#===============================================================
#COUNTDOWN TIMER

import time as t

my_time = int(input('Enter the time in seconds: '))

for i in reversed(range(0, my_time)):
    seconds = i % 60
    minutes = int(i / 60) % 60
    hours = int(i / 3600)

    print(f'Time: {hours:02}:{minutes:02}:{seconds:02}')

    t.sleep(1)
    
print('Times Up!!!')





#IMROVED VERSION WITH INPUT VALIDATION
import time as t

#ask the user to input time
while True: 
    time_input = input('Enter timer: ')

    if time_input == "":
        print('Time cannot be empty.')
        continue

    try:
        clock = int(time_input)
    except ValueError:
        print('Input should be a number.')
        continue

    if clock <= 0:
        print('Enter a positive time.')
        continue

    for i in reversed(range(0, clock)):
        seconds = i % 60
        minutes = int(i / 60) % 60
        hours = int(i / 3600)

        print(f'Time: {hours:02}:{minutes:02}:{seconds:02}')

        t.sleep(1)
    
    print('Times Up!!!')
    break



#SUM AND COUNT OF EVEN NUMBERS IN A RANGE

'''
GOAL:
Use a for loop to iterate through a range of integers, sum 
the even numbers, and count how many even numbers appear.

Requirements:
Read two integers start and end (assume start <= end).
Iterate from start to end inclusive.
Compute (a) the sum of all even numbers in that range 
and (b) the count of those even numbers.
Print the results as shown in the sample.

Sample Input: 
2 9
Sample Output:
Sum of evens: 20
Count of evens: 4
'''

while True:
    start = input('Enter a start number: ').strip()
    end = input('Enter an end number: ').strip()

    try: 
        num_start = int(start)
    except ValueError:
        print('Input should be integer.')
    try:
        num_end = int(end)
    except ValueError:
        print('Input should be an integer.')
        continue

    if num_start >= num_end:
        print('Starting numbers should be less than the ending number.')
    else:
        total_number = 0
        total_sum = 0
        for i in range(num_start, num_end+1):
            if i % 2 == 0:
                total_number += 1
                total_sum += i
        print(f'Sum of evens: {total_sum}')
        print(f'Count of evens: {total_number}')
        break

#FREQUENCY OF WORDS (CASE SENSITIVE)
'''
GOAL:
Use a for loop to build a frequency count of words 
from a single-line sentence, demonstrating iteration 
over a list and dictionary updates.

Requirements:
Read a single line of text.
Split the line into words, normalize to lowercase, 
and remove simple punctuation (.,!?).
Use a for loop to count how many times each word appears.
Print each word and its count in alphabetical order.

SAMPLE INPUT:
Hello world! Hello, Python. hello?

SAMPLE OUTPUT:
hello: 3
python: 1
world: 1
'''
user_input = input('Enter words: ').strip()

for i in '.,!?':
    user_input = user_input.replace(i, "")

print(f'Normalize input: {user_input}')
num_words = user_input.lower().split()

storage_words = dict()
for j in num_words:
    if j in storage_words:
        storage_words[j] += 1
    else:
        storage_words[j] = 1

for p in sorted(storage_words):
    print(f'{p}: {storage_words[p]}')
