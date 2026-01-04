#CELSIUS TO FARENHEIGHT AND VICE VERSA

unit = input('Enter the unit: F or C ')

temp = float(input('Enter your temperature: '))

to_farenheight = round((temp * 9) /5 + 32, 2)
to_celcius = round((temp - 32) *5 /9, 2)
if unit == 'C':
    print(f'Your {temp}°C is {to_farenheight} °F')
elif unit == 'F':
    print(f'Your {temp}°F is {to_celcius} °C')
else:
    print(f'{unit} is Invalid unit format')