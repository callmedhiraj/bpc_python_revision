# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 19:09:45 2026

@author: LENOVO
"""

list1 = [3, 10, 13, 12]
list2 =  [] # Blank list
print(type(list1)) #<class 'list'>
list2.append(25)

print(list2)

#positive index
print(list1[2])
#using -ive index
print(list1[-2])

## list can have hetrogeneous items inside it
player = [11, "Krishna", "Flute Competition", 1, "Adi Kaal"]

print(f" The members are {player}")

for item in list1:
    print(item)
   
i = 0
for i in range(0, len(list1)):
    print(list1[i] , " " , end="")
    

