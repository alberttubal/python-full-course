# -------------------------------
# CREATION AND BASIC PROPERTIES
# -------------------------------
# A tuple is:
# - ordered
# - immutable (structure cannot be changed after creation)
# - can contain any Python object (including other containers)
# - hashable as a whole only if all elements are hashable

empty = ()
nums = (1, 2, 3)
mixed = (1, "two", 3.0, None)
nested = ((1, 2), ("a", "b"))

# Single-element tuple requires a trailing comma
single = (3,)
not_a_tuple = (3)   # this is an int, not a tuple

# Parentheses are optional in many contexts
implicit = 1, 2, 3

print("empty:", empty)
print("nums:", nums)
print("mixed:", mixed)
print("nested:", nested)
print("single-element tuple:", single, "type:", type(single))
print("not a tuple:", not_a_tuple, "type:", type(not_a_tuple))
print("implicit tuple:", implicit)

# -------------------------------
# ACCESS, INDEXING, SLICING, LENGTH
# -------------------------------
t = (10, 20, 30, 40)
print(t[0])      # 10
print(t[-1])     # 40
print(t[1:3])    # (20, 30)  (stop is exclusive)
print(t[::2])    # (10, 30)  (step)
print(len(t))    # 4

# Slicing returns a tuple
slice_example = t[1:4]
print("slice_example:", slice_example, "type:", type(slice_example))

# -------------------------------
# IMMUTABILITY: HOW TO "CHANGE" A TUPLE
# -------------------------------
# You cannot assign to t[i] or call mutating methods on tuples.
try:
    t[0] = 99
except TypeError as e:
    print("Attempt to modify tuple element raises:", e)

# To "modify": create a new tuple or convert to list, mutate, convert back
t2 = t + (50,)            # concatenation creates a new tuple
print("concatenated:", t2)

lst = list(t)
lst.append(60)
t3 = tuple(lst)
print("convert->mutate->tuple:", t3)

# -------------------------------
# MUTABILITY OF CONTAINED OBJECTS
# -------------------------------
# Tuples are immutable, but they can contain mutable objects (lists, dicts).
tu = ([1], [2])
print("before mutating inner list:", tu)
tu[0].append(99)          # inner list mutated
print("after mutating inner list:", tu)

# Use deepcopy to get independent nested copies
import copy
deep = copy.deepcopy(tu)
deep[0].append(100)
print("original after deepcopy change:", tu, "deep copy:", deep)

# -------------------------------
# METHODS AND BUILT-INS
# -------------------------------
a = (3, 1, 2, 2)
print("count of 2:", a.count(2))     # number of occurrences
print("index of 2:", a.index(2))     # index of first occurrence

# Concatenation and repetition
d = a + (4, 5)
e = a * 2
print("concat:", d, "repeat:", e)

# Membership and length
print("membership:", 2 in a, 9 in a)  # True, False
print("length:", len(a))

# Useful built-ins
print("min, max:", min(a), max(a))
print("tuple from iterable:", tuple(range(3)))

# -------------------------------
# UNPACKING AND ITERATION
# -------------------------------
nums = (1, 2, 3, 4)
for i, v in enumerate(nums):
    print(i, v)

# Unpacking
x, y, z, w = nums
print("unpacked:", x, y, z, w)

# Extended unpacking
first, *middle, last = nums
print("first, middle, last:", first, middle, last)

# Swapping using tuple unpacking
a_val, b_val = 1, 2
a_val, b_val = b_val, a_val
print("swapped:", a_val, b_val)

# -------------------------------
# PERFORMANCE AND USE CASES
# -------------------------------
# - Tuples are slightly more memory-efficient and can be faster for iteration/access.
# - Use tuples for fixed collections, heterogeneous records, or when immutability/hashability is needed.
# - Membership 'in' is O(n); use set/dict for faster membership checks.

# Example: using tuple as dict key (only if elements are hashable)
coords = (10, 20)
dct = {coords: "point A"}
print("dict with tuple key:", dct)

# -------------------------------
# COMMON PITFALLS AND BEST PRACTICES
# -------------------------------
# - Don't expect list methods on tuples (append, pop, remove, etc. do not exist).
# - Be careful with mutable elements inside tuples.
# - To "modify" a tuple, build a new tuple or convert to list and back.
# - Use trailing comma for single-element tuples.

# -------------------------------
# FILTERING AND TRANSFORMING (functional style)
# -------------------------------
t = (1, 2, 3, 4, 5)
# Build a new tuple with comprehension-like expression via generator -> tuple()
filtered = tuple(x for x in t if x % 2 == 0)
squared = tuple(x * x for x in t)
print("filtered (evens):", filtered)
print("squared:", squared)

# -------------------------------
# COMPARISONS WITH LISTS (quick notes)
# -------------------------------
# - Lists: mutable, methods for mutation, used for collections that change.
# - Tuples: immutable, slightly faster, used for fixed records and hashable keys.
# - Convert between them: list(t) and tuple(l)

# -------------------------------
# EXERCISES (try these)
# -------------------------------
# 1) Create a tuple of 5 colors, attempt to change one element (observe error),
#    then convert to list, change, and convert back to tuple.
colors = ("red", "green", "blue", "yellow", "purple")
print("exercise 1 initial:", colors)
try:
    colors[0] = "orange"
except TypeError as e:
    print("exercise 1 mutation error:", e)
colors_list = list(colors)
colors_list[0] = "orange"
colors = tuple(colors_list)
print("exercise 1 after convert->mutate->tuple:", colors)

# 2) Given nested = ((1,2),(3,4)), show that deep copy is identical for immutables.
nested = ((1, 2), (3, 4))
nested_copy = copy.deepcopy(nested)
print("exercise 2 original:", nested, "deep copy:", nested_copy)

# 3) Use a generator expression to build squares of numbers 1..10 divisible by 3, convert to tuple.
squares_div3 = tuple(x * x for x in range(1, 11) if x % 3 == 0)
print("exercise 3:", squares_div3)

# 4) Unpack a tuple into variables and use extended unpacking
tup = (0, 1, 2, 3, 4, 5)
first, *middle, last = tup
print("exercise 4 unpack:", first, middle, last)

# -------------------------------
# QUICK REFERENCE CHEAT-SHEET
# -------------------------------
# Create:        t = () or t = (1, 2, 3)
# Single item:   t = (3,)
# Index:         t[i], t[-1]
# Slice:         t[a:b:c]  (returns a tuple; stop is exclusive)
# Concatenate:   t1 + t2
# Repeat:        t * n
# Convert:       list(t) or tuple(iterable)
# Methods:       t.count(x), t.index(x)
# Length:        len(t)
# Membership:    x in t

# -------------------------------
# END OF GUIDE
# -------------------------------
