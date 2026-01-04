
'''
Statement	Where valid	
break	     inside for / while loops only
continue	 inside for / while loops only
return	     inside a function only	
pass	     anywhere a statement is allowed
'''








# break / continue (only in loops)
for i in range(5):
    if i == 2:
        continue   # skip printing 2
    if i == 4:
        break      # stop loop at 4

# return (only inside function)
def add(a, b):
    return a + b

# pass (works anywhere)
if True:
    pass
