#STRING METHODS
#use string methods by calling them on the input string usuallly
#after  input().strip()

#Choose the method based on the task: tranform case, test content
#split/join, trim/pad, replace/translate, or format/encode

#For interactive input: Always .strip() first then chain methods
#and assign the result if you need to keep it.

'RULE OF THUMB'
#read → strip → validate → normalize (case) → clean (translate/re) 
# → split → filter → aggregate → format output.  


########################################################################
#CASE AND TITLE TRANSFORMATIONS
#   WHEN TO USE: normalize user text for comparison or display.

'SYNTAX'
s = input("Text: ").strip()        # remove leading/trailing whitespace from the user's input

s_lower = s.lower()                # convert all characters to lowercase
s_upper = s.upper()                # convert all characters to uppercase
s_title = s.title()                # capitalize the first letter of each word (words split on whitespace and punctuation)
s_cap = s.capitalize()             # capitalize the first character of the string and make the rest lowercase
s_swap = s.swapcase()              # swap case: lowercase -> uppercase and uppercase -> lowercase for each character
s_casefold = s.casefold()          # aggressive lowercase for caseless matching (better for Unicode case-insensitive comparisons)

print('===================================================')
print(f's.lower(): {s_lower}')
print(f's.upper(): {s_upper}')
print(f's.title(): {s_title}')
print(f's.capitalize(): {s_cap}')
print(f's.swapcase(): {s_swap}')
print(f's.casefold(): {s_casefold}')
print('===================================================')
 
########################################################################


########################################################################
# SEARCHING AND TESTING
# WHEN TO USE: find substrings or check properties before logic

text = input('Enter text: ')               # read a line of text from the user (returns a str)

# SYNTAX

idx = text.find('happy')                   # return index of first occurrence of 'happy'; returns -1 if not found
idx = text.rfind('happy')                  # return index of last occurrence of 'happy'; returns -1 if not found
idx = text.index('happy')                  # return index of first occurrence of 'happy'; raises ValueError if not found
starts_with_at = text.startswith('@')      # return True if text begins with '@', otherwise False
ends_with_s = text.endswith('s')           # return True if text ends with 's', otherwise False
count = text.count('happy')                # return the number of non-overlapping occurrences of 'happy' in text

print('========================================================')
s = "@support I am very happy today, really happy! #goodvibes"

# 1. CHECKING PREFIX (startswith)
# Logic: We only want to reply if the user is actually talking to us (@support).
if s.startswith("@support"):
    print("This message is addressed to Support.")

# 2. CHECKING SUFFIX (endswith)
# Logic: Check if the user used a specific hashtag at the end.
if s.endswith("#goodvibes"):
    print("This is a positive post.")

# 3. COUNTING (count)
# Logic: See how enthusiastic the user is by counting the word 'happy'.
happiness_level = s.count("happy")
print(f"The user said 'happy' {happiness_level} times.")

# 4. FINDING SAFELY (find)
# Logic: Check for a keyword. We use 'find' because if 'sad' isn't there,
# we don't want the program to crash; we just want a -1 result.
sad_index = s.find("sad")
if sad_index == -1:
    print("User did not mention being sad.")
else:
    print(f"User mentioned 'sad' at index {sad_index}.")

# 5. FINDING FROM RIGHT (rfind)
# Logic: Find the location of the *last* time they said "happy".
last_happy_index = s.rfind("happy")
print(f"The last mention of 'happy' starts at index {last_happy_index}.")

# 6. FINDING STRICTLY (index)
# Logic: We are 100% sure 'happy' exists because we counted it earlier.
# If 'happy' was missing, this line would crash the script with a ValueError.
first_happy_idx = s.index("happy")
print(f"The first mention of 'happy' is at index {first_happy_idx}.")
print('========================================================')
########################################################################


########################################################################
#CHARACTER TEST
#   WHEN TO USE: validate input format (numbers, identifiers, whitespace)

'SYNTAX'

s.isalnum()        # True if all characters are alphanumeric (letters or digits) and there is at least one character
s.isalpha()        # True if all characters are alphabetic (letters) and there is at least one character
s.isdecimal()      # True if all characters are decimal characters (0–9 in many scripts) and there is at least one character
s.isdigit()        # True if all characters are digits (includes superscripts/subscripts and other digit characters); at least one char
s.isnumeric()      # True if all characters are numeric (digits, fractions, roman numerals in some locales, etc.); at least one char
s.isidentifier()   # True if the string is a valid Python identifier (letters, digits, underscore; cannot start with digit)
s.islower()        # True if there is at least one cased character and all cased characters are lowercase
s.isupper()        # True if there is at least one cased character and all cased characters are uppercase
s.istitle()        # True if the string is titlecased: each word starts with an uppercase letter followed by lowercase letters
s.isspace()        # True if the string contains only whitespace characters (spaces, tabs, newlines) and is non-empty
s.isprintable()    # True if all characters are printable or the string is empty; False for control characters like '\x00'
s.isascii()        # True if all characters are ASCII (code points < 128); empty string returns True

#GENERAL METHOD OOF USAGE
#   if s.method():
#       code block
########################################################################

########################################################################
#SPLITTING JOINING PARTITIONING
#   WHEN TO USE: tokenize input or build strings from lists

'SYNTAX'

parts = s.split(sep=None, maxsplit=-1)   # split s by sep into a list (None => any whitespace); maxsplit limits splits; usage: parts = s.split() or parts = s.split(',', 2)
parts = s.rsplit(sep=None, maxsplit=-1)  # split from the right; useful to keep the left part intact and get the last N pieces; usage: parts = s.rsplit(',', 1)
lines = s.splitlines(keepends=False)      # split on line boundaries (\n, \r\n, etc.); keepends=True preserves newline chars; usage: lines = s.splitlines()
head, sep, tail = s.partition(sep)        # split at first sep into (before, sep, after); if sep not found -> (s, '', ''); usage: head,sep,tail = s.partition('@')
result = sep.join(iterable)               # join strings from iterable with sep between items; all items must be str; usage: result = ', '.join(words) or text = '\n'.join(lines)

text = "apple, banana, cherry"

# Basic split by comma and space
print(text.split(", "))  
# Output: ['apple', 'banana', 'cherry']

# Split by whitespace (default)
text2 = "  one   two  three  "
print(text2.split())     
# Output: ['one', 'two', 'three'] (Notice empty strings are removed)

# Limiting splits
print(text.split(", ", maxsplit=1)) 
# Output: ['apple', 'banana, cherry'] (Stops after 1st split)

path = "home/user/documents/file.txt"

# Split only the last part (useful for extracting filenames)
print(path.rsplit("/", maxsplit=1)) 
# Output: ['home/user/documents', 'file.txt']

multiline_text = "Line 1\nLine 2\nLine 3"

print(multiline_text.splitlines())
# Output: ['Line 1', 'Line 2', 'Line 3']

print(multiline_text.splitlines(keepends=True))
# Output: ['Line 1\n', 'Line 2\n', 'Line 3']

email = "username@example.com"

head, sep, tail = email.partition("@")

print(head) # Output: 'username'
print(sep)  # Output: '@'
print(tail) # Output: 'example.com'

# Useful for config lines like "key=value"

words = ['Python', 'is', 'awesome']

# Join with a space
sentence = " ".join(words)
print(sentence)
# Output: "Python is awesome"

# Join with a specific delimiter
csv_row = ",".join(['Name', 'Age', 'City'])
print(csv_row)
# Output: "Name,Age,City"

########################################################################

#TRIMMING AND PADDING
#   WHEN TO USE: remove unwanted chars or align output

'SYNTAX'
s.strip(chars=None)        # Removes leading and trailing characters (default: whitespace).
s.lstrip(chars)            # Removes leading characters.
s.rstrip(chars)            # Removes trailing characters.
s.ljust(width, fillchar=' ')  # Pads the string on the left side with fillchar (default: spaces).
s.rjust(width, fillchar=' ')  # Pads the string on the right side with fillchar (default: spaces).
s.center(width, fillchar=' ') # Centers the string, padding both sides.
s.zfill(width)             # Pads the string on the left with zeros to match the given width.


# Default: Remove whitespace
raw_text = "   hello world\n"
print(raw_text.strip())
# Output: 'hello world'

# Custom: Remove specific characters
# Notice it removes "w" and "." regardless of order
url = "www.example.com"
print(url.strip("w.ocm"))
# Output: 'example'

path = "/usr/local/bin"
print(path.lstrip("/"))
# Output: 'usr/local/bin'

filename = "report.txt"
print(filename.rstrip(".txt"))
# Output: 'repor'  <-- CAREFUL!
# Note: It removed 't', 'x', and 't'. 
# Since 'report' ends in 'r', and 'r' is not in ".txt", 
# it stopped there.

# Pad with spaces (default)
print("Menu".ljust(10) + "Price")
# Output: 'Menu      Price'

# Pad with custom character
print("Chapter 1".ljust(20, "."))
# Output: 'Chapter 1...........'

amount = "500"
print(amount.rjust(8, "0"))
# Output: '00000500'

title = " Welcome "
print(title.center(20, "-"))
# Output: '----- Welcome ------'

#######################################################################


#REPLACEMENT AND TRANSLATIONS
#   WHEN TO USE: remove or replace characters


'SYNTAX'
s2 = s.replace(old, new, count=-1)
trans = str.maketrans(fromstr, tostr, deletions)
s2 = s.translate(trans)
s2 = s.removeprefix(pref); s2 = s.removesuffix(suf)

text = "banana"

# Replace all 'a' with 'o'
print(text.replace("a", "o"))
# Output: 'bonono'

# Replace only the first 2 occurrences
print(text.replace("a", "o", 2))
# Output: 'bonona'

# Goal: Swap vowels for numbers, and remove 'x'
original = "text example x"

# 1. Create the map: e->3, a->4, delete 'x'
trans_table = str.maketrans("ea", "34", "x")

# 2. Apply the map
print(original.translate(trans_table))
# Output: 't3xt 34mpl3 ' (Notice 'x' is gone)

s = "PyTest.py"

# Safer than rstrip("py") which might remove the 'p' in 'up'
print(s.removesuffix(".py"))  
# Output: 'PyTest'

print(s.removeprefix("Py"))
# Output: 'Test.py'

######################################################################

#FORMATTING AND ENCODING
#   WHEN TO USE: build formatted output or convert to bytes

'SYNTAX'
s.format(*args, **kwargs)
s.format_map(mapping)
b = s.encode(encoding='utf-8')
s.expandtabs(tabsize=8)

# Positional arguments
print("Result: {0}, Score: {1}".format("Win", 98))
# Output: 'Result: Win, Score: 98'

# Keyword arguments (more readable)
print("User: {name}, Role: {role}".format(name="Alice", role="Admin"))
# Output: 'User: Alice, Role: Admin'

data = {'item': 'Laptop', 'price': 1200}

# Note: No ** unpacking needed here
print("Item: {item}, Cost: ${price}".format_map(data))
# Output: 'Item: Laptop, Cost: $1200'

text = "résumé"

# Convert to bytes
byte_data = text.encode("utf-8")
print(byte_data)
# Output: b'r\xc3\xa9sum\xc3\xa9'

# To reverse this, you would use byte_data.decode("utf-8")

s = "Col1\tCol2\tCol3"

print(s.expandtabs(4))
# Output: 'Col1    Col2    Col3' (Tabs became 4 spaces)


#=====================================================================
#                          EXCERCISE 
#=====================================================================
'USER INPUT VALIDATOR'
#username should not more than 12 characters
#username must not contain spaces
#username must not contain digit


username = input('Enter username: ')

if len(username) > 12:
    print(f'Username {username} should not have more than 12 characters.')
elif username.find(' ') != -1:
    print(f'Username {username} should not contain spaces.')
elif username.isalpha() != True:
    print(f'Username {username} should not contain digits')
else:
    print(f'Welcome {username}!!!')



#CAPITALIZE EACH LETTER IN EACH WORD IN AN INPUT SENTENCE
# Write a Python program that takes a sentence from the user and capitalizes the first letter of each word in the sentence.

#Requirements:
#Use the title() method to capitalize the first letter of each word.
#Ensure the program handles multiple spaces between words correctly.

sentence = input('Enter one sentence: ')

print(sentence.title().strip('- =+'))


#REMOVE ALL VOWELS
'''
Write a Python program that removes all vowels 
(i.e., 'a', 'e', 'i', 'o', 'u') from a given string. 
The program should work for both uppercase and lowercase vowels.

Requirements:
Use the replace() method to remove vowels.
Convert the string to lowercase to handle both upper and lower case vowels.
'''

string = input('Enter words: ')

for i in 'aeiouAEIOU':
    string = string.replace(i, '')

#OR
remove = string.maketrans('', '', 'aeiouAEIOU')

print(f'Words: {string}')

print(f'translate: {string.translate(remove)}')



#WORD FREQUENCY COUNTER
'''
GOAL:
Count words in a user sentence, case‑insensitive, 
ignoring punctuation.

Requirements:
Read input with input().strip().
Normalize with casefold() or lower().
Remove punctuation (use str.translate + str.maketrans or re.sub).
Split into words and return counts sorted alphabetically.
'''
import string
from collections import Counter

sentence = input('Input: ').strip()
print(f'Input: {sentence}')

remove = str.maketrans("", "", string.punctuation)

cleaned = sentence.translate(remove).lower()

tokens = cleaned.split()

word_counter = Counter(tokens)

for word in sorted(word_counter):
    print(f'{word} {word_counter[word]}')


#USERNAME VALIDATOR
''''
Username Validator
Goal: Validate a username entered by the user and 
normalize it for storage.

Requirements:
Prompt user for a username and strip() it.
Reject empty input.
Accept only valid Python identifiers or alphanumeric 
strings (choose one rule) using isidentifier() or 
isalnum().

If valid, print a normalized version (lowercase) and a 
zero‑padded user id (use zfill).
'''


while True:
    user_name = input('Enter your username: ').strip()

    if user_name == "":
        print('Username input is empty.')
        continue

    if user_name.isalnum() is not True:
        print(f'Valid username: {user_name.lower()}')
        print(f'Assigned ID: {str(user_name).zfill(10)}')
        break
    else:
        print(f'Username {user_name} is invalid.')
        continue


#ROW CLEANER AND REJOINER

''''
GOAL:
Clean a CSV row from user input and reformat it 
consistently.

Requirements:
Read a CSV line (e.g., " Alice , 30, New York ").
Trim whitespace around each field.
Normalize case for the name (title case) and city 
(title case).
Rejoin fields with a single comma and no extra spaces.
'''

#SAMPLE INPUT:
'''
Input:   alice , 30 , new york
Output: Alice,30,New York
'''
# CSV Row Cleaner and Rejoiner
# Step 1: Capture input (simulate user input)
input_row = input("Enter a CSV row: ")

# Step 2: Split the input into fields, trim whitespace, and normalize case
fields = input_row.split(",")  # Split the row into fields based on commas
cleaned_fields = [field.strip().title() if i != 1 else field.strip() for i, field in enumerate(fields)]

# Step 3: Rejoin the fields with a single comma
output_row = ",".join(cleaned_fields)

# Step 4: Print the result
print(f'Input: {input_row}')
print(f'Output: {output_row}')



#FORMATTER FOR SIMPLE REPORT

'''
GOAL:
Build one-line formatted report from user inputs
(name, score, rank)

Requirements: 
Read name, score(int), and rank(int) with input().strip()
Normalize name to title case().
Format score  as right aligned in 6 and rank zero-padded
to 3 digits.
'''

while True:
    name = input('Enter your name: ').strip().title()
    if name == "":
        print('Name cannot be empty.')
        continue

    score = input('Enter your score: ').strip()
    if score == "":
        print('Score cannot be empty.')
        continue
    try:
        score_num = int(score)
    except ValueError:
        print('Score should be a number.')
        continue
    if score_num < 1:
        print('Score cannot be negative.')
        continue
        
    rank = input('Enter your rank: ').strip()
    if rank == "":
        print('Rank cannot be empty.')
        continue
    try:
        rank_num = int(rank)
    except ValueError:
        print('Rank should be a number.')
        continue
    if rank_num < 1:
        print('Rank cannot be negative.')
        continue

    print('Output: ')
    print(f'Name: {name} | Score: {score_num:>6} | Rank: {rank_num:03}')

    break


