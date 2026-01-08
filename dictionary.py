#DICTIONARIES       = a collection of key value pairs
#                   = value can be any type


#To define a dictionary: 

my_dictionary_version1 = dict()    #or
my_dictionary_version2 = {}

print(f'=============================='*2)
print('               DEFINING A DICTIONARY')
print(f'=============================='*2)
print(f'Version 1:      {type(my_dictionary_version1)}')
print(f'Version 2:      {type(my_dictionary_version2)}')

print(f'============================'*2)
print('            EXAMPLE')
print(f'============================'*2)

person1 = dict([
    ('first_name', 'jhon'),
    ('second_name', 'doe'),
    ('last_name', 'richards'),
    ('age', '21'),
    ('favourite_colors', ['blue', 'black']),
    ('active', True)
    ])

person2 = dict(
    first_name = 'deanne',
    second_name = 'cleric',
    last_name = 'tubal',
    age = '32',
    favourite_colors = ['red', 'blue'],
    active = False
    )

print(f'Dictionary one:         {person1}')
print(f'Dictionary two:         {person2}')

print(f'============================'*2)
print('            ACCESSING AND VALUE AND KEYS')
print(f'============================'*2)
#dict[key]
print(f'By index:       {person1['first_name'].capitalize()}')
print(f'By index:       {person1['second_name'].capitalize()}')
print(f'By index:       {person1["last_name"].capitalize()}')
print(f'By index:       {person1['active']}\n')

#.get() method
f_name = person2.get('first_name')
s_name = person2.get('second_name')
l_name = person2.get('last_name')
age = person2.get('age')
f_colors = person2.get('defafe')
vwrvwrv = person2.get('fwrfwf')

print(f'get() method:       {f_name}')
print(f'get() method:       {s_name}')
print(f'get() method:       {l_name}')
print(f'get() method:       {age}')
print(f'get() method:       {f_colors}')
print(f'get() method:       {vwrvwrv}')

print(f'============================'*2)
print('            ADDING NEW VALUE PAIRS')
print(f'============================'*2)
'SYNTAX'
#   dict[key] = value
person1['sports'] = 'scoccer'

print(f'Updated dictionary:     {person1}')

print(f'============================'*2)
print('             MODIFYING VALUE IN DICT')
print(f'============================'*2)
'SYNTAX'
#   dict[key] = new_value
person1['first_name'] = 'Harry'

print(f'Updated Dictionary:     {person1}')


print(f'============================'*2)
print('             REMOVING KEY VALUE PAIRS')
print(f'============================'*2)
'SYNTAX'
# del dict[key]


print(f'============================'*2)
print('             ITERATING DICTIONARIES')
print(f'============================'*2)

for key, value in person1.items():
    print(f'Key: {key}   \nValue: {value} ')






