#ARITHMETIC 

girfriends = 0

girfriends += 2
girfriends -= 1
girfriends *= 3
girfriends /= 2
girfriends **= 2

remainder = girfriends % 2
print('=============================================')
print(f'You have {girfriends} girlfriends')
print(f'even or odd {remainder}')
print('=============================================')


#BUILT IN MATH 
print('=============================================')
x = 3.14
y = -4
z = 5
print('BUILT IN MATH')
print(f'round: {round(x)}')
print(f'abs(): {abs(y)}')
print(f'pow() {pow(2,3)}')
print(f'max() {max(x,y,z)}')
print(f'min() {min(x,y,z)}')
print('=============================================')

import math
print('=============================================')
print('import math')
print(f'pi {math.pi}')
print(f'math.e {math.e}')
print(f'sqrt(): {math.sqrt(9)}')
print(f'ceil(): {math.ceil(11.5)}')
print(f'floor(): {math.floor(11.5)}')
print('=============================================')


#----EXCERCISE1 ----
#CIRCUMFERENCE OF CIRCLE CALCULATOR

print('=============================================')
import math

radius = float(input('Enter the radius of circle: '))
pi = math.pi

area = 2 * pi * radius

print(f'Circumference of circle: {area}')
print('=============================================')

print('=============================================')
import math

radius = int(input('Enter the radius of circle: '))
area = math.pi * pow(radius, 2)

print(f'Area of the circle is: {round(area, 2)} cm2')
print('=============================================')

print('=============================================')

'RIGHT TRIANGLE CALCULATOR'

import math

a = float(input('Enter the side A: '))
b = float(input('Enter the side B: '))

hypoteneous = math.sqrt(pow(a, 2) + pow(b, 2))

print(f'The hypoteneous is: {round(hypoteneous, 2)}')
print('=============================================')
