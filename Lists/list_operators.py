# -*- coding: utf-8 -*-
"""
Created on Sat Mar 28 11:41:03 2026

@author: LENOVO
"""

# '+'
l1 = ["BPC", "ORCHID"]
l2 = ["NCC", "Shanker dev"]

l3 = l1+l2

l1 += l2  ### l1 = l1 + l2

print(l1)

l4 = 3*l2
print(l4)
del l1[0] #remove BPC
print(l1)

#print(l1.pop()) #removes the last item and gives you the value
print(l1.pop(1)) #removes the value from the given index and provides you 
                #the exact
                #that was removed
print(l1)

#remove() : removes the item from the list leaf-node
#remove(i) : removes the item from the position specified


