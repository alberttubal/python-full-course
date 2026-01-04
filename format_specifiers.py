#FORMAT SPECIFIERS = FORMATS A VALUE BASED ON THE WHAT 
#                    FLAGS, WIDTH, PRECISION, AND TYPE APPLIED


'GENERAL SYNTAX'
#f"{value:[flags][width][.precision][type]}"

'FLAGS'
#  :<      = left-align the value within the field
#  :>      = right-align the value within the field
#  :^      = center-align the value within the field
#  :=      = pad the field with zeroes for numeric values
#  :+      = force sign display (positive or negative)
#  :-      = display only negative sign for negative values
#  :       = add a space before positive numbers
#  :0      = pad the field with zeroes (numeric)
#  :,      = use a comma for thousands separator

'WIDTH'
#  :(number)       = allocate that many spaces (minimum field width)

'PRECISION'
#  :.(number)f     = round to decimal places (fixed point)
#  :.(number)g     = significant digits for general format

'TYPE'
#  :s       = string (default)
#  :c       = character
#  :d       = signed decimal integer
#  :b       = binary integer
#  :o       = octal integer
#  :x       = hexadecimal integer (lowercase)
#  :X       = hexadecimal integer (uppercase)
#  :n       = number (localized format, uses locale settings)
#  :f       = fixed-point number
#  :F       = fixed-point number (same as f, but shows "NaN" or "Infinity")
#  :e       = scientific notation (lowercase)
#  :E       = scientific notation (uppercase)
#  :g       = general format (auto switch between fixed-point and scientific)
#  :G       = general format (auto switch between fixed-point and scientific, uppercase)
#  :%       = percentage format


'EXAMPLE'
print('================================')
num = 1234.567

print(f"{num:.2f}")     # :.(number)f → 1234.57
print(f"{num:10}")      # :(number)   → '    1234.567'
print(f"{num:03}")      # :03         → '1234.567' (zero padded if shorter)
print(f"{num:<10}")     # :<          → '1234.567  '
print(f"{num:>10}")     # :>          → '  1234.567'
print(f"{num:^10}")     # :^          → ' 1234.567 '
print(f"{num:+}")       # :+          → '+1234.567'
print(f"{num:=+10}")    # :=          → '+   1234.567'
print(f"{num: }")       # : (space)   → ' 1234.567'
print(f"{num:,}")       # :,          → '1,234.567'
print('================================')

'For example: '
price1 = 982.6923
price2 = -43.09345
price3 = 12.54

print('===============================')
print(f'Price1: {price1:.1f}') #1 decimal places
print(f'Price1: {price1:.2f}') #2 decimal places
print(f'Price1: {price1:.3f}') #3 decimal places
print('===============================')

print('================================')
print(f'Price2: {price2:6.2f}')
print(f'Price1: {price1:.2f}') 
print(f'Price1: {price1:<+.2f}') 
print(f'Price1: {price1:=+,.2f}') #should be sequence when formating
print('================================')



'EXAMPLE COMBINING ALL'

fnum = 1234.567
print(f"{fnum:,+10.2f}")   # :,+10.2f  → ' 1,234.57' (comma, width 10, 2 decimals, fixed-point)

val = -1234.0
print(f"{val:*>10.1f}")    # :*>10.1f  → '***-1234.0' (star padding, width 10, 1 decimal, fixed-point)

i = 1234
print(f"{i:0=10d}")        # :0=10d    → '0000001234' (zero padding, width 10, decimal)

pi = 3.14159
print(f"{pi:10.3f}")       # :10.3f    → '     3.142' (width 10, 3 decimals, fixed-point)

big = 1234567
print(f"{big:,.2f}")       # :,.2f     → '1,234,567.00' (comma, 2 decimals, fixed-point)

val2 = -9876.54321
print(f"{val2:<+15.4f}")   # :<+15.4f  → '-9876.5432     ' (left-align, show sign, width 15, 4 decimals)

val3 = -1234
print(f"{val3: 10.2f}")    # : 10.2f   → ' -1234.57' (space flag, width 10, 2 decimals, fixed-point)

n = 1000
print(f"{n:0>12b}")        # :0>12b    → '0000001111101000' (zero padding, width 12, binary)

h = 255
print(f"{h:0=8X}")         # :0=8X     → '000000FF' (zero padding, width 8, uppercase hex)

big2 = 98765
print(f"{big2:,.3f}")      # :,.3f     → '98,765.000' (comma, 3 decimals, fixed-point)