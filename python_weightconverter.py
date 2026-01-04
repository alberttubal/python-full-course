'''
Docstring for python_weightconverter
'''

#Weight Converter

weight = float(input('Enter your weight: '))

unit = input('Enter the unit: (Kg or Lbs) ')

to_kg = round(weight / 2.205, 2)
to_lbs = round(weight * 2.205,2)

if unit == 'Kg':
    print(f'Your {weight} in {unit}')
    print(f'{weight}{unit} is {to_lbs} lbs')
elif unit == 'Lbs':
    print(f'Your {weight} in {unit}')
    print(f'{weight}{unit} is {to_kg} kg')
else:
    print('Invalid ')