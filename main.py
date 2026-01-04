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



        