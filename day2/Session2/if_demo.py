# -*- coding: utf-8 -*-
gender = 'O'
if gender == 'M':
    print('You are male')

#unconditional statement
print('Bye')

"""
Print the smallest of the three numbers read from the user
"""
## read three numbers
num1 = int(input("Enter the first number"))
num2 = int(input("Enter the Second number "))
num3  = int(input("Enter the third number "))

#result = min(num1, num2, num3)
if (num1 <= num2) and (num1<= num3):
    result = num1
elif num2 <= num1 and num2 <= num3:
    result = num2
else:
    result = num3
    

print(f"The min of three numbers are {result}")    
