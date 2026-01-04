# NESTED LOOPS = loop within another loop (outer, inner)
#               outer loop:
                        #inner loop:


print('for loops')
print('================================')
for i in range (1, 10):
    print(i, end = "")   # in one line
    

#Iterate 3 Time
for u in range(1, 4):   # or range(4)
    for i in range(1, 10):
        print(i, end = "")
        break

print('================================') 

#Iterate 3 Times in separate lines
for u in range(1, 4):   # or range(4)
    for i in range(1, 10):
        print(i, end = "")
    print()
    
#====================================================
#            EXERCISE
#====================================================

rows = int(input('Enter the number of rows: '))
columns = int(input('Enter the number of columns: '))
symbol = input('Enter symbol: ')


for i in range(rows):
    for j in range(columns):
        print(symbol, end = "")
    print()

#Write a Python program that reads a positive integer 
# n and prints an n × n multiplication table formatted 
# as a grid. Each cell at row i and column j (1‑based) 
# should contain the product i × j. Align columns so 
# numbers line up neatly.


# Requirements: 
# Read a single integer n from input.
# Print n rows, each row containing n 
# numbers separated by a single space.
# Use nested loops to generate the table (an outer 
# loop for rows, an inner loop for columns).
# Align columns so that each number occupies 
# the same width (use string formatting).

num = int(input('Enter a number: ').strip())

max_value = num * num
width = len(str(max_value))

for i in range(1, num + 1):
    row_items = []
    for j in range(1, num + 1):
        row_items.append(str(i * j).rjust(width))
    print(" ".join(row_items))

for l in row_items:
    print(l)