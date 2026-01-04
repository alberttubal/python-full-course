#RECURSIVE FUNCTION / RECURSION

# A recursive function is a function that 
# calls itself until it doesn’t.

'SYNTAX'
'''
def fn():
    # ...
    fn()
    # ...
'''

#Additionally, a recursive function needs to have a 
# condition to stop calling itself. So you need to 
# add an if statement like this:
'''
def fn():
    # ...
    if condition:
        # stop calling itself
    else:
        fn()
    # ...
'''


#example
def count(num):

    print(num)

    num_next = num -1
    if num_next >  0:
        count(num_next)


count(10)


# RECURSION EXERCISES
#========================================================


#FACTORIAL

def factorial_recursive(n):
    """
    GOAL
    Implement factorial(n) recursively and compare 
    its result and runtime with an iterative version.

    Problem: Return 𝑛! for nonnegative integer n.
    Constraints: n >= 0; handle n = 0 as base case.
    """
    if n == 0:
        return 1
    
    if n < 0:
        raise ValueError('Must me positive number.')
    
    if n == 1000:
        raise TimeoutError('Max length')
    return n * factorial_recursive(n -1)


print(factorial_recursive(10))
print(factorial_recursive(19))
print(factorial_recursive(100)) 


def factorial_iterative(n):
    """Return n! using an iterative loop.""" 
    if n < 0: raise ValueError("n must be nonnegative") 
    result = 1 
    for i in range(2, n + 1): result *= i
    return result

if __name__ == "__main__":
    print(factorial_iterative(10))




 