#COMMENTS

'''
    Block Comments
    Inline Comments
'''

'BLOCK COMMENTS'
# increase price by 5%
price = price * 1.05     


'INLINE COMMENTS'
salary = 120000
salary = salary * 1.02   # increase salary by 2%

print(salary)


#PYTHON DOCSTRINGS

'ONE LINE DOCSTRINGS'
def quicksort():
    """ sort the list using quicksort algorithm """

'MULTILINE DOCSTRINGS'
def increase(salary, percentage, rating):
    """ increase salary base on rating and percentage
    rating 1 - 2 no increase
    rating 3 - 4 increase 5%
    rating 4 - 6 increase 10%
    """