#INDEXING = accessing elements of a sequence using [] (index operator)
    # [start : end : step]

#For example credit card number

credit_card_number = '1234-5678-9'
        #             0 1 2 3 4 5 6 7 8 9 10 'not including spaces

print('+++++++++++++++++++++++++++++++++++++++++++++')
print(f'Card Number: {credit_card_number}')
print(f'At index [0]: ', credit_card_number[0]) #first number
print(f'At index [-1]: ', credit_card_number[-1]) #negative is reverse index so last number
print(f'First 4 card number [0:4]: {credit_card_number[0 : 4]}') # first 4 numbers
print(f'Second 4 card number [5:9]: {credit_card_number[5 : 9]}') # next 4 numbers 
print(f'Hide the first 4 numbers [5:]: {credit_card_number[5 :  ]}') # except the first four digits
print(f'List every 2nd digit [::2]: {credit_card_number[  :   : 2]}') # every 2nd digit
print(f'List every 3rd digit [::3]: {credit_card_number[  :   : 3]}') # every 3rd digit
print('+++++++++++++++++++++++++++++++++++++++++++++')


#EXCERCISE 
'LAST 4 DIGITS OF THE CREDIT CARD'

card_number = '0723-4324-9867-4220'

last_4_digit = card_number[15 : 19] #or [-4:]
print('==================================')
print(f'Card Number: {card_number}')
print(f'Last 4 digit: XXXX-XXXX-XXXX-{last_4_digit}')
print('==================================')


'REVERSE THE CARD NUMBER'

landbank_card = '2454-5242-0798-5674'

reversed = landbank_card[::-1]

print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@')
print(f'Card Number: {landbank_card}')
print(f'Reversed Card  Number: {reversed}')
print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@')


