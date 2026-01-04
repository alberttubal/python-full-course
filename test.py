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
print(f'{add_pairs(a, b)}')
print(f'{subtract_pairs(a, b)}')
print(f'{to_multiply(a, b)}')