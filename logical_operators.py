#Logical Opearators = to evaluate multiple conditions
    # and = atleast 1 condition must be true
    # or = both condition must be true
    # not = inverts the condition (not False, not True)


#DISCOUNT EVALUATOR PROGRAM
is_vip = bool(input('VIP? True or False: '))
total_purchase = float(input('Enter Total amount: '))
is_outstanding = bool(input('True or False: '))

if (is_vip == True or total_purchase > 100) and is_outstanding == False:
    print(f'You are VIP: ')
    print(f'You are eligible for discoun!!!')
else:
    print(f'You are not VIP')
    print(f'You are not eligible for discount')



#CONDITIONAL EXPRESSION = a one line short cut for if else statement 
'FORMULA' #x if conditio else y


#GRADE PASSER PROGRAM


student_grade = float(input('Enter your grade: '))

is_pass = "You've Passed" if student_grade > 70 else "You failed" 

print(is_pass)


#LEAP YEAR EVALUATOR
year = int(input('Enter year: '))

is_leap_year = "Leap Year" if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)) else "Not Leap Year"

print(is_leap_year) 

#VOTING ELIGIBILITY 

voters_age = int(input('Enter your voters age: '))

is_eligible = 'Can Vote' if voters_age >= 18 else 'Cannot Vote'

print(is_eligible)
