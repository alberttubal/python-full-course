# -------------------------------
# CREATION AND BASIC PROPERTIES
# -------------------------------
# A list is:
# - ordered
# - mutable (elements can be changed)
# - can contain any Python object (including other containers)

empty = []
nums = [1, 2, 3]
mixed = [1, "two", 3.0, None]
nested = [[1, 2], ["a", "b"]]

# -------------------------------
# ACCESS, INDEXING, SLICING, LENGTH
# -------------------------------
a = [10, 20, 30, 40]
print(a[0])    # 10
print(a[-1])   # 40
print(a[1:3])  # [20, 30]  (stop is exclusive)
print(a[::2])  # [10, 30]  (step)
print(len(a))  # 4

# -------------------------------
# MUTATING LISTS: ADD, CHANGE, REMOVE
# -------------------------------
lst = [1, 2, 3]
lst[0] = 10                 # modify by index
lst.append(4)               # add at end
lst.extend([5, 6])          # add multiple elements
lst.insert(1, 99)           # insert at index 1
print("after adds:", lst)   # [10, 99, 2, 3, 4, 5, 6]

val = lst.pop()             # remove and return last element
print("popped:", val, "list:", lst)
val2 = lst.pop(1)           # remove and return element at index 1
print("popped index 1:", val2, "list:", lst)

lst.remove(2)               # remove first occurrence of value 2
print("after remove(2):", lst)

del lst[0]                  # delete by index
print("after del lst[0]:", lst)

lst.clear()                 # empty the list
print("after clear:", lst)

# -------------------------------
# USEFUL METHODS AND BUILT-INS
# -------------------------------
a = [3, 1, 2]
a.sort()                    # in-place sort -> [1,2,3]
b = sorted(a, reverse=True) # returns new list -> [3,2,1]
print("sorted in-place:", a, "sorted new:", b)

print("index of 2:", a.index(2))   # index of first occurrence
print("count of 2:", a.count(2))   # number of occurrences

c = a.copy()                # shallow copy
d = a + [4, 5]              # concatenation
e = a * 2                   # repetition
print("copy, concat, repeat:", c, d, e)

print("membership:", 2 in a, 9 in a)  # True, False

# -------------------------------
# ITERATION, ENUMERATE, COMPREHENSIONS
# -------------------------------
nums = [1, 2, 3, 4]
for i, v in enumerate(nums):
    print(i, v)

squares = [x * x for x in nums if x % 2 == 0]  # list comprehension
print("squares of evens:", squares)

# generator expression (lazy)
gen = (x * x for x in nums)
print("generator next:", next(gen))  # consumes first value

# -------------------------------
# NESTING, SHALLOW VS DEEP COPY, MUTABILITY
# -------------------------------
a = [[1], [2]]
b = a.copy()                # shallow copy: outer list copied, inner lists referenced
b[0].append(99)
print("shallow copy effect:", "a:", a, "b:", b)

import copy
c = copy.deepcopy(a)       # deep copy: duplicates nested objects
c[0].append(100)
print("deep copy effect:", "a:", a, "c:", c)

# -------------------------------
# PERFORMANCE NOTES AND PITFALLS
# -------------------------------
# - append() is amortized O(1)
# - insert/delete at arbitrary index is O(n) (elements shift)
# - membership 'in' is O(n) for lists; use set/dict for O(1) average membership
# - avoid modifying a list while iterating over it; iterate over a copy if needed

# Example pitfall: modifying while iterating
lst = [1, 2, 3, 4]
for x in lst:              # don't remove from lst here
    if x % 2 == 0:
        lst.remove(x)      # leads to skipped elements
print("bad modify while iterating:", lst)

# Safe alternative
lst = [1, 2, 3, 4]
lst = [x for x in lst if x % 2 != 0]  # comprehension to filter
print("safe filtered list:", lst)

# -------------------------------
# RANGE CHECKS AND COMPARISONS (common gotcha)
# -------------------------------
n = 10
# Correct: check between 6 and 20 inclusive
print("6 <= n <= 20:", 6 <= n <= 20)
# Incorrect chaining example (does not mean between 6 and 20)
print("6 >= n <= 20 means (6 >= n) and (n <= 20):", 6 >= n <= 20)

# -------------------------------
# QUICK REFERENCE CHEAT-SHEET
# -------------------------------
# Create:        lst = []
# Index:         lst[i], lst[-1]
# Slice:         lst[a:b:c]
# Add:           lst.append(x), lst.extend(iterable), lst.insert(i, x)
# Remove:        del lst[i], lst.pop(), lst.pop(i), lst.remove(value), lst.clear()
# Copy:          new = lst.copy() or lst[:] or list(lst)
# Sort:          lst.sort() or sorted(lst)
# Comprehension: [expr for x in iterable if cond]
# Length:        len(lst)
# Membership:    x in lst

# -------------------------------
# PRACTICE EXERCISES (try these)
# -------------------------------
# 1) Create a list of 5 colors, add one, remove one, print result.
colors = ["red", "green", "blue", "yellow", "purple"]
colors.append("orange")
colors.remove("green")
print("exercise 1:", colors)

# 2) Given nested = [[1,2],[3,4]], make a deep copy and modify inner list without affecting original.
nested = [[1, 2], [3, 4]]
nested_copy = copy.deepcopy(nested)
nested_copy[0].append(99)
print("exercise 2 original:", nested, "copy:", nested_copy)

# 3) Use a comprehension to build squares of numbers 1..10 that are divisible by 3.
squares_div3 = [x*x for x in range(1, 11) if x % 3 == 0]
print("exercise 3:", squares_div3)


items = [3, 1, 4, 1, 5]

print('========================================================')
print('                          INITIAL LIST')
print('========================================================')
print(f'Initial List:                       {items}')
items[0] = 10
print(f'Modify the first element to 10:     {items}')
items.append(9)
print(f'Append value 9:                     {items}')
items.extend([2, 6])
print(f'Extend by [2, 6]:                   {items}')
items.insert(2, 7)
print(f'Insert 7 at index 2:                {items}')
items.remove(1)
print(f'Remove first occurence of 1:        {items}')
last__value = items.pop()
print(f'Popped the last value:              {items}\
      {last__value}')
index_3_popped = items.pop(3)
print(f'Popped at index 3:                  {items}   \
      {index_3_popped}')
del items[0]
print(f'Delete index 0:                     {items}')
print(f'Reverse in place:                   {items[::-1]}')
items.sort()
print(f'Sort in place:                      {items}')
items.clear()
print(f'Clear the list:                     {items}')



# ---------- 1. Quick overview ----------
# Unpacking assigns elements from an iterable to variables in a single statement.
# Works with lists, tuples, strings, and any iterable.
# The number of targets must match the number of items unless you use a starred target.

# ---------- 2. Basic unpacking ----------
print('='*20,'Basic Unpacking','='*20)
lst = [10, 20, 30, 40, 50]
one, two, three, four, five = lst
print(f'Original List:      {lst}')
print('Assigned:            one, two, three, four, five = lst')
print(f'one:    {one}')
print(f'two:    {two}')
print(f'three:  {three}')
print(f'four:   {four}')
print(f'five:   {five}')
print('='*57)

# Mismatch example (uncomment to see the error)
# a, b = lst  # ValueError: too many values to unpack (expected 2)

# Use when you know exact length
print('================ Tuple & String Unpacking ===============')
text = 'string'
l1, l2, l3, l4, l5, l6 = text
print(f'Text:       {text}')
print(f' l1: {l1}\n l2: {l2}\n l3: {l3}\n l4: {l4}\n l5: {l5}\n l6: {l6}')
tup = (50, 60, 70, 80, 90, 100)
five, six, seven, eight, nine, ten = tup
print(f'Tuple:     {tup}')
print(f' five:    {five}\
      \n six:     {six}\
      \n seven:   {seven}\
      \n eight:   {eight} \
      \n nine:    {nine}\
      \n ten:     {ten}')
print('=======================================================')


# ---------- 3. Starred (extended) unpacking ----------
print("\n--- Starred unpacking ---")
data = [1, 2, 3, 4, 5]
head, *middle, tail = data
print("head:", head)        # 1
print("middle:", middle)    # [2, 3, 4]
print("tail:", tail)        # 5

# Starred target always becomes a list
first, *rest = [9, 8, 7]
print("first:", first, "rest (type):", rest, type(rest))

# Common patterns
head, *tail = data          # head is first, tail is list of remaining
*head, tail = data          # tail is last, head is list of preceding

# Only one starred target is allowed per assignment (for clarity)
# a, *b, *c = [1,2,3]  # SyntaxError

# ---------- 4. Nested unpacking ----------
print("\n--- Nested unpacking ---")
nested = [1, (2, 3), [4, 5]]
p, (q, r), [s, t] = nested
print("p,q,r,s,t:", p, q, r, s, t)

# More complex example: unpacking rows of structured data
rows = [
    ("Alice", (1990, "Engineer")),
    ("Bob", (1985, "Designer")),
]
for name, (year, role) in rows:
    print(f"{name} born {year} works as {role}")

# ---------- 5. Unpacking with functions and loops ----------
print("\n--- Unpacking with functions and loops ---")
# Argument unpacking
def add(a, b, c):
    return a + b + c
vals = [1, 2, 3]
print("add(*vals):", add(*vals))  # expands list into positional args

# Keyword argument unpacking (dict)
def greet(first, last):
    return f"Hello {first} {last}"
d = {"first": "Jane", "last": "Doe"}
print("greet(**d):", greet(**d))

# Loop unpacking
pairs = [(1, 'a'), (2, 'b'), (3, 'c')]
for num, ch in pairs:
    print(num, ch)

# Unpacking with enumerate
for idx, value in enumerate(["x", "y", "z"]):
    print("index", idx, "value", value)

# ---------- 6. Common errors and pitfalls ----------
print("\n--- Common errors and pitfalls ---")
# 1) ValueError on mismatch:
try: a, b = [1, 2, 3] 
except ValueError as e: print("Mismatch error:", e)

# 2) Starred target consumes everything else; be mindful of memory for large iterables
# 3) Unpacking a generator consumes it:
gen = (i for i in range(3))
a, b, c = gen
print("generator unpack:", a, b, c)
# gen is now exhausted

# 4) Too many starred targets is a SyntaxError (only one starred target allowed in assignment)

# ---------- 7. Performance notes ----------
print("\n--- Performance notes ---")
# - Unpacking iterates over the source. For lists/tuples of known size this is O(n) to read n items.
# - Starred unpacking creates a new list for the starred target; avoid capturing huge remainders.
# - For very large sequences, consider using iterators and manual consumption (e.g., next()) to avoid copies.

# Example: safe head/tail without creating a large list for tail
from itertools import islice
def head_and_first_n(iterable, n):
    it = iter(iterable)
    head = next(it, None)
    first_n = list(islice(it, n))
    return head, first_n

big = range(10_000_000)
h, first100 = head_and_first_n(big, 100)
print("head of big:", h, "len(first100):", len(first100))

# ---------- 8. Practical patterns and best practices ----------
print("\n--- Practical patterns and best practices ---")
# - Use unpacking for clarity: (x, y) = point
# - Use starred unpacking for flexible APIs: head, *rest = items
# - Validate length when unpacking user input: use try/except or explicit checks
def safe_unpack(seq, n):
    if len(seq) != n:
        raise ValueError(f"Expected {n} items, got {len(seq)}")
    return tuple(seq)

# - Prefer explicit variable names for readability
# - Avoid using starred unpacking to swallow large amounts of data unintentionally

# ---------- 9. Short exercises with self-checks ----------
print("\n--- Exercises (self-check) ---")
#===================================================
#              EXERCISES
#===================================================

#SWAP FIRST AND LAST USING UNPACKING
def swap_first_last(lst):
    """
    Swaps the first and last element without using 
    a temporary variable.
    """
    first, *middle, last = lst
    lst = last, *middle, first
    return lst

def swap_first_last_new(lst):
    first, *middle, last = lst
    new_lst = last, *middle, first
    return [new_lst]
#----------------------------------------------------#
lst = [2, 3, 5, 8, 0, 1, 6, 7]
print('==============================================')
print(f'Original list: {lst}')
print(f'In place swap: {swap_first_last(lst)}')
print(f'New list swap: {swap_first_last_new(lst)}')
print('==============================================')


#EXTRACT HEAD AND LAST 2 ELEMENTS

def extract_headtail(lst):
    head, *middle, tail1, tail2 = lst
    print(f'Original list: {lst}')
    new_lst = head, tail1, tail2
    print(f'head: {head} tail1: {tail1} tail2: {tail2}')
    return new_lst

tup = (10, 20, 30, 40, 50)
print(extract_headtail(tup))
print('==============================================')



        
print("Exercise 1 passed:", swap_first_last(lst))
print("Exercise 2 passed:", swap_first_last_new(lst))
print("Exercise 3 passed:", extract_headtail(lst))

# ---------- 10. Quick reference ----------
QUICK_REF = """
Basic: a, b, c = iterable
Starred: head, *tail = iterable
Nested: a, (b, c) = nested_iterable
Args: func(*args), kwargs: func(**kwargs)
Errors: ValueError on mismatch; SyntaxError for multiple starred targets
Notes: Starred target is always a list; unpacking consumes generators
"""
print("\n--- Quick reference ---")
print(QUICK_REF)

# End of cheat-sheet
