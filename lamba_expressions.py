#LAMBDA EXPERSSIONS

#Python lambda expressions allow you to define 
# anonymous functions.

# Anonymous functions are functions without names. 
# The anonymous functions are useful when you need 
# to use them once.

# A lambda expression typically contains one or 
# more arguments, but it can have only one expression.

'SYNTAX'
# lambda paramters: expression

print('===============================================================')
print('|                      FUNCTION VERSION                       |')
print('===============================================================')
#FUNCTION VERSION
def get_full_name(first_name, last_name, formatter):
    return formatter(first_name, last_name)

def first_last(first_name, last_name):
    return f'{first_name.title()} {last_name.title()}'

def last_first(first_name, last_name):
    return f'{last_name.title()} {first_name.title()}'

def capslock(first_name, last_name):
    return f'{first_name.upper()} {last_name.upper()}'

def lowkey(first_name, last_name):
    return f'{first_name.lower()} {last_name.lower()}'

def sentence_key(first_name, last_name):
    return f'{first_name.capitalize()} {last_name.capitalize()}'

print('===============================================================')
print(f'First Last Formatter: \
            {get_full_name('Deanne Cleric', 'Tubal', first_last)}')
print(f'Last First Formatter: \
            {get_full_name(first_name = 'Deanne Cleric', formatter= last_first, last_name = 'tubal')}')
print(f'Capslock Formatter: \
              {get_full_name(formatter = capslock, first_name= 'deanne cleric', last_name='tubal')}')
print(f'Lower Case Formatter: \
            {get_full_name(formatter=lowkey, last_name='tubal', first_name='deanne cleric')}')
print(f'Sentence Key Formatter: \
          {get_full_name('deanne cleric', 'tubal', sentence_key)}')
print('===============================================================')



print('===============================================================')
print('                       LAMBDA VERSION')
print('===============================================================')
#LAMBDA VERSION
print(f'First Last Formatter:             \
{get_full_name('deanne cleric', 'tubal', \
lambda f_name, l_name : f'{f_name.title()} {l_name.title()}')}')    #function first last

print(f'Last First Formatter:             \
{get_full_name('deanne cleric', 'tubal', \
lambda f_n, l_n: f'{l_n.title()} {f_n.title()}')}')

print(f'Capslock Formatter:               \
{get_full_name('deanne cleric', 'tubal', \
lambda f, l : f'{f.upper()} {l.upper()}')}')

print(f'Lower Case Formatter:             \
{get_full_name('deanne cleric', 'tubal', \
lambda f, l : f'{f.lower()} {l.lower()}')}')

print(f'Sentence Key Formatter:           \
{get_full_name('deanne cleric', 'tubal', \
lambda f, l : f'{f.capitalize()} {l.capitalize()}')}')

#---------------------------------------------------------------
#                    EXERCISES
#--------------------------------------------------------------- 

#CUSTOM MULTIPLIER
def apply_function(number, function):
    return f'{function(number)}'

print(f'Multiplier :{apply_function(5, lambda num : num * 2)}')



#HIGH ORDER STRING TRANSORMATION
def uppercase_format(text):         #UPPERCASE FORMATTER
    return text.upper()

def lowercase_format(text):         #LOWERCASE FORMATTER
    return text.lower()

def sentencecase_format(text):   #SENTENCE CASE FORMATTER
    return text.capitalize()

def titlecase_format(text):       #TITLE CASE FORMATTER
    return text.title()



def transform_string(string, formatter):    #main function
    return f'{formatter(string)}'

print('======================================================')
print('               FORMATTER')
print('======================================================')

text =  'deanne cleric tubal grabe ka gwapo'

print(f'Uppercase Format:      \
      {transform_string(text, uppercase_format)}')
print(f'Lowercase Format:      \
      {transform_string(text, lowercase_format)}')
print(f'Sentencecase Format:   \
      {transform_string(text, sentencecase_format)}.')
print(f'Titlecase Format:      \
      {transform_string(text, titlecase_format)}')

print('=====================================================')
print('                 LAMBDA VERSION')
print('=====================================================')

print(f'Uppercase Format:       \
        {transform_string('deanne cleric tubal makagwapo', \
        lambda text : text.upper())}')
print(f'Lowercase Format:       \
        {transform_string('deanne cleric tubal makagwapo', \
        lambda text: text.lower())}')
print(f'Sentencecase Format:      \
      {transform_string('deanne cleric tubal makagwapo', \
        lambda text : text.capitalize())}.')
print(f'Titlecase Format:         \
      {transform_string('deanne cleric tubal makagwapo', \
        lambda text : text.title())}')



#FUNCTION OPERATION APPLIER

def apply_operation(num1, num2, operator):
    return operator(num1, num2)

print('=======================================================')
print('               OPERATION APPLIER')
print('=======================================================')
print('Numbers is 4: apply 5 OPERATION')
print(f'Addition Operator:          \
    {apply_operation(4, 4, \
    lambda number1, number2 : number1 + number2):.2f}')
print(f'Subtraction Operator:       \
    {apply_operation(4, 4, \
    lambda num1, num2 : num1 - num2):.2f}')
print(f'Multiplication Operation:   \
    {apply_operation(4, 4, \
    lambda num1, num2 : num1 * num2):.2f}')
print(f'Division Operation:         \
    {apply_operation(4, 4,  \
    lambda num1, num2 : num1 / num2):.2f}')
print(f'Modulo Operator:            \
    {apply_operation(4, 4, \
    lambda num1, num2 : num1 % num2):.2f}')

#FILTER ODD NUMBER

def filter_numbers(nums, function):
    return [num for num in nums if function(num)]


print(f'Filter even numbers: \
    {filter_numbers(nums=[1,2,3,4,5,6,7,8,9,10], \
    function=lambda number: number % 2 == 0)}')







