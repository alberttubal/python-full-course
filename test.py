my_dictionary = {
    'first_name': 'Deanne',
    'middle_name': 'Marie',
    'last_name': 'Tubal',
    'age': 21,
    'email': 'deanne@example.com',
    'is_active': True,
    'roles': ['developer', 'mentor'],
    'preferences': {'theme': 'dark', 'language': 'en'},
    'scores': (88, 92, 79),
    'height_cm': 162.5,
    'joined': '2024-09-15',
    'notes': None,
}

string_dict = {k: v for k, v in my_dictionary.items() if isinstance(v, str)}
bool_dict   = {k: v for k, v in my_dictionary.items() if isinstance(v, bool)}
int_dict    = {k: v for k, v in my_dictionary.items() if isinstance(v, int) and not isinstance(v, bool)}
float_dict  = {k: v for k, v in my_dictionary.items() if isinstance(v, float)}
list_dict   = {k: v for k, v in my_dictionary.items() if isinstance(v, list)}
tup_dict    = {k: v for k, v in my_dictionary.items() if isinstance(v, tuple)}
set_dict    = {k: v for k, v in my_dictionary.items() if isinstance(v, set)}
nested_dict = {k: v for k, v in my_dictionary.items() if isinstance(v, dict)}
print('=' * 50)
print(f'String Dictionary:   {string_dict}')
print(f'Boolean Dictionary:  {bool_dict}')
print(f'Integer Dictionary:  {int_dict}')
print(f'Float Dictionary:    {float_dict}')
print(f'List Dictionary:     {list_dict}')
print(f'Tuple Dictionary:    {tup_dict}')
print(f'Set Dictionary:      {set_dict}')
print(f'Nested Dictionary:   {nested_dict}')
print('=' * 50)


