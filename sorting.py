#SORTING COLLECTIONS


#   sort()     = returns none  (sorts the actual list)
#   sorted()   = returns a copy of sorted list (creates a new copy)


"""
Key points (short):
- list.sort() is a list method that sorts in place and returns None.
- sorted(iterable) is a built-in that returns a new list and accepts any iterable.
- Both use Timsort, are stable, and accept key and reverse parameters.
"""

def demo_in_place_sort():
    print("DEMO: list.sort() (in-place, returns None)")
    lst = [3, 1, 4, 1, 5]
    print(" original list:", lst)
    result = lst.sort()            # sorts in place
    print(" after lst.sort():", lst)   # mutated list
    print(" return value of lst.sort():", result)  # None
    print("-" * 60)


def demo_sorted_function():
    print("DEMO: sorted() (returns new list, original unchanged)")
    tup = (3, 1, 4, 1, 5)
    print(" original tuple:", tup)
    new_list = sorted(tup)         # returns a new list
    print(" sorted result (new_list):", new_list)
    print(" original tuple after sorted():", tup)  # unchanged
    print("-" * 60)


def demo_key_and_reverse():
    print("DEMO: key and reverse parameters")
    words = ["Banana", "apple", "cherry", "Apricot"]
    print(" original words:", words)

    # sorted with key and reverse
    sorted_words = sorted(words, key=str.lower, reverse=True)
    print(" sorted(words, key=str.lower, reverse=True):", sorted_words)

    # in-place sort with same options
    words.sort(key=str.lower, reverse=True)
    print(" words after words.sort(key=str.lower, reverse=True):", words)
    print("-" * 60)


def demo_input_types():
    print("DEMO: sorted() accepts any iterable; list.sort() only works on lists")
    s = {5, 2, 9}
    print(" set:", s)
    try:
        s.sort()  # sets have no sort method
    except AttributeError as e:
        print(" calling s.sort() raises:", e)

    # sorted works on set, generator, string, etc.
    print(" sorted(set):", sorted(s))
    print(" sorted(generator):", sorted(x for x in range(5, 0, -1)))
    print(" sorted(string):", sorted("bca"))
    print("-" * 60)


def demo_chaining_and_return_values():
    print("DEMO: chaining and return semantics")
    lst = [5, 2, 9]
    # Wrong: expecting a list from lst.sort()
    try:
        chained = lst.sort().reverse()  # lst.sort() returns None -> AttributeError
    except Exception as e:
        print(" lst.sort().reverse() fails because lst.sort() returns None:", type(e).__name__, e)

    # Correct patterns
    lst = [5, 2, 9]
    lst.sort()               # in-place
    lst.reverse()            # in-place reverse
    print(" after lst.sort(); lst.reverse():", lst)

    # Or use sorted() and chain because it returns a list
    new = sorted([5, 2, 9])
    new.reverse()
    print(" sorted([...]) then reverse():", new)
    print("-" * 60)


def demo_performance_notes():
    print("DEMO: performance notes")
    print(" Both use Timsort (O(n log n) average).")
    print(" list.sort() sorts in place and uses less extra memory.")
    print(" sorted() allocates a new list of size n (extra memory).")
    print(" Use list.sort() when you can mutate the list and want slightly lower memory usage.")
    print(" Use sorted() when you need to keep the original or input is not a list.")
    print("-" * 60)


def demo_common_pitfalls():
    print("DEMO: common pitfalls and best practices")
    # Pitfall 1: assigning result of list.sort()
    lst = [3, 1, 2]
    sorted_lst = lst.sort()   # sorted_lst is None
    print(" lst after lst.sort():", lst)
    print(" sorted_lst (assigned from lst.sort()):", sorted_lst)

    # Pitfall 2: expecting sorted() to return same type as input
    tup = (3, 1, 2)
    out = sorted(tup)
    print(" sorted(tuple) returns a list, not a tuple:", out, "type:", type(out))

    # Pitfall 3: forgetting key semantics
    people = [("Alice", 30), ("bob", 25), ("Charlie", 25)]
    # sort by name case-insensitively
    by_name = sorted(people, key=lambda p: p[0].lower())
    print(" sorted by name (case-insensitive):", by_name)

    # Pitfall 4: stability usage (sort by multiple keys)
    data = [("a", 2), ("b", 1), ("a", 1)]
    # stable sort: first sort by second key, then by first key
    data_sorted = sorted(data, key=lambda x: x[1])   # sort by second element
    data_sorted = sorted(data_sorted, key=lambda x: x[0])  # then by first element
    print(" stable multi-step sort result:", data_sorted)
    print("-" * 60)


def cheat_sheet_comments():
    # Quick reference (comments only)
    cheat = """
    CHEAT SHEET:
    - list.sort(key=None, reverse=False): sorts list in place, returns None.
    - sorted(iterable, key=None, reverse=False): returns a new list.
    - Use key to provide a function that extracts a comparison key from each element.
    - Use reverse=True for descending order.
    - sorted() accepts any iterable (tuple, set, generator, string).
    - list.sort() is slightly more memory efficient for large lists.
    - Both are stable sorts (equal keys preserve original order).
    """
    print(cheat)


def examples_showing_key_reverse():
    print("EXAMPLES: key and reverse usage with numbers and tuples")
    nums = [10, -2, 3, 0]
    print(" original nums:", nums)
    print(" sorted by absolute value:", sorted(nums, key=abs))
    print(" sorted descending:", sorted(nums, reverse=True))

    records = [("alice", 3), ("Bob", 2), ("charlie", 2)]
    # sort by count ascending, then by name case-insensitive
    records_sorted = sorted(records, key=lambda r: (r[1], r[0].lower()))
    print(" records sorted by (count, name.lower()):", records_sorted)
    print("-" * 60)


if __name__ == "__main__":
    demo_in_place_sort()
    demo_sorted_function()
    demo_key_and_reverse()
    demo_input_types()
    demo_chaining_and_return_values()
    demo_performance_notes()
    demo_common_pitfalls()
    cheat_sheet_comments()
    examples_showing_key_reverse()

#==============================================================
#                   EXERCISES
#==============================================================

#Sort a list in place
nums = [5, 2, 9, 1, 5, 6]

def sort_ascend(lst):
    return lst.sort()

print(f'Sorted List: {sort_ascend(nums)}')