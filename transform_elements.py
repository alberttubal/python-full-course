#map() = iterates over all elements in a list/tuple
#      = returns new iterator

'SYNTAX'

# iterator = map(function, list)    #function or lambda

bonus = [100, 200, 300]

double = map(lambda num : num * 2, bonus)

print(f'Bonus: {tuple(double)}')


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