#map()      = iterates over all elements in a list/tuple
#           = returns new iterator
#filter()   = iterates and filters elements in a list/tuple
#           = returns new iterator
#reduce()   = iterates over all elements in a list/tuple
#           = returns a single value not a list 


'SYNTAX'

# iterator = map(function, list)      #function or lambda
# iterator = filter(function, list)   #function or lambda
# iterator = reduce(functions, list)  #function or lambda

from functools import reduce


bonus = [100, 200, 300]

double = map(lambda num : num * 2, bonus)
greater_than_100 = filter(lambda i : i > 100, bonus)
sum_of_all = reduce(lambda a, b: a + b, bonus)

print(f'====================================')
print(f'Original list:      {bonus}')
print(f'map():              {list(double)}')
print(f'filter():           {list(greater_than_100)}')     #exclude 100
print(f'reduce():           {sum_of_all}')
print(f'====================================')

#UPPER CASE CONVERTER
def upper(lst):
    return lst.upper()

names = ['david', 'peter', 'jenifer']

uppercase_name = map(upper, names)
print(f'Uppercase names: {list(uppercase_name)}')

carts = [['SmartPhone', 400],
         ['Tablet', 450],
         ['Laptop', 700]]

def taxation(lst, tax = float(0.1)):
    return lst[0], lst[1], lst[1] * tax


carts = map(taxation, carts)

print(f'Taxation: {list(carts)}')



#==========================================================
#                       EXERCISE
#==========================================================


def string_to_int(lst) -> int:
    return int(lst)
string = ['1','20','300']


print('='*50)
print(f'Original string:       {string}')
print(f'Original Type:         {[type(i) for i in string]}')
to_int = list(map(string_to_int, string))

print(f'Converted:             {to_int}')
print(f'Type:                 ',  [type(i) for i in to_int])
print(f'All ints?             {all(isinstance(i, int) for i in to_int)}')
print('==================================================')


print('==================================================')
print('                   REVERSED')
print('==================================================')

number = [1, 200, 500]

to_string = list(map(lambda x: str(x), number))

print(f'Original String:       {number}')
print(f'Original Type:         {[type(i) for i in string]}')
print(f'Converted:             {to_string}')
print(f'Type:                  {[type(i) for i in to_string]}')
print(f'All strings:           {all(isinstance(i, str) for i in to_string)}')

###################################################################
#NORMALIZE NAMES WITH LAMBDA

names = ['alice', 'BOB', 'ChArLie']

def normalize_names(lst):
    to_normal = list(map(lambda name: name.title(), lst))
    return to_normal

print('=================================================')
print('              TITLE CASE')
print('=================================================')
print(f'Original names:       {names}')
print(f'Normalize names:      {normalize_names(names)}')


print('=================================================')
print('              UPPER CASE')
print('=================================================')
def normalize_to_uppercase(lst):
    to_uppercase = list(map(lambda i: i.upper(), lst))
    return to_uppercase
print(f'Original names:             {names}')
print(f'Normalize to Uppercase:     {normalize_to_uppercase(names)}')


print('=================================================')
print('              LOWER CASE')
print('=================================================')
def normalize_to_lowercase(lst):
    to_lowercase = list(map(lambda i: i.lower(), lst))
    return to_lowercase
print(f'Original names:              {names}')
print(f'Normalize to lowercase:      {normalize_to_lowercase(names)}')

print('=================================================')
print('              SENTENCE CASE')
print('=================================================')
def normalize_to_sentencecase(lst):
    to_sentencecase = list(map(lambda i: i.capitalize(), lst))
    return to_sentencecase
print(f'Original names:              {names}')
print(f'Normalize to Sentencecase:   {normalize_to_sentencecase(names)}')


#APPLY FUNCTION TO ITERABLES

def add_pairs(lst_a, lst_b):
    to_add = list(map(lambda a, b: a + b, lst_a, lst_b))
    return to_add

def subtract_pairs(lst1, lst2):
    to_subtract = list(map(lambda i, j : i - j, lst1, lst2))
    return to_subtract

def to_multiply(arr1, arr2):
    to_multiply = list(map(lambda i, j: i * j, arr1, arr2))
    return to_multiply


a = [1,2,3]
b = [10,20,30]
print(f'Original list: {a}, {b}')
print(f'Add list:           {add_pairs(a, b)}')
print(f'Subtract list:      {subtract_pairs(a, b)}')
print(f'Multiply list:      {to_multiply(a, b)}')


#NORMALLIZE AND SCALE NNUMERIC LIST(map)

raw_scores = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

def normalize(lst):
    return lst / 100

def scale(m):
    return lambda x: x * m


normalize_list = list(map(normalize, raw_scores))
scaled_scores = list(map(scale(5), normalize_list))


print(f'Normalize raw scores:          {normalize_list}')
print(f'Scaled normalize scores:       {scaled_scores}')



#FILTER VALID EMAIL ADDRESS
candidates = ["a@b.com","nope","user@domain","x@y.co"]

def is_email(lst):
    return '@' in lst and '.' in lst.split('@')[-1]

filtered_emails = filter(is_email, candidates)

print('===================================================')
print(f'Original emails:           {candidates}')
print(f'Filtered emails:           {list(filtered_emails)}')


#=====================================================
#CHAIN MAP FILTERING FOR TEXT PROCESSING
from functools import reduce
sentences = ["Hello World", "Map Filter Reduce are neat"]


words_lower = map(str.lower, sentences)
words_iter = map(lambda s: s.split(), words_lower)
flatten = lambda acc, lst: acc + lst 
flattened_words = reduce(flatten, words_iter, [])

reduced_3 = filter(lambda words: len(words) > 3, flattened_words)

print('================================================================')
print(f'Original sentences:             {sentences}')
print(f'Lowercase words:                {list(map(lambda w: w.lower(), sentences ))}')
print(f'Separated words:                {list(map(lambda s: s.split(), map(str.lower, sentences)))}')
print(f'Flattenned words:               {flattened_words}')
print(f'Longer than 3 characters:       {list(reduced_3)}')


#PARALLE TRANSFORM AND PAIRWISE REDUCE

from functools import reduce 

a=[1,2,3]
b=[4,5,6]

def multp(a, b):
    return a * b

def add(a, b):
    return a + b

product = map(multp, a, b)          #map(lambda a, b: a * b, a, b)
sum_all = reduce(add, product)      #reduce(lambda a, b: a + b, product)
print('====================================================')
print('              PARALLEL TRANSFORM AND PAIRWISE REDUCE')
print(f'Original Lists: \nA:         {a}\nB:         {b}')
print(f'Product:    {list(map(multp, a, b))}')
print(f'Sum:        {sum_all}')
print('**********************************************************')