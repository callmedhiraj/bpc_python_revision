# -*- coding: utf-8 -*-
"""
Created on Sun Mar 22 20:27:08 2026

@author: LENOVO
"""
roll_numbers = [10, 12, 19, 23, 25] # CR roll numbers candidates

tuple1 = ('radha', 'krishna', 'goku')



# to see the list of all the items
print(type(tuple1))

for member in tuple1:
    if member == "krishna":
        print("Krishna found")
        break
    else:
        print(f"The member is {member}")



