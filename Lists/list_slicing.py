# -*- coding: utf-8 -*-
"""
Created on Sat Mar 28 10:46:07 2026

@author: LENOVO
"""

l1 = [1, 4, 5, 6, 7, 2, 9, 5, 4]

l2 = l1[0:3] #end-1

print(l2) #0, 1, 2

#missing the initial value
#list_name[start:end]
print(l1[:]) # whole list will be selected
print(l1[3:]) # starting form 3 index going upto last index
print(l1[2:5]) #5, ..7

my_list =[5, 7, 9, 8, 2, 3]
print(my_list[2:8:1])

print(my_list[1:4:1])

print(my_list[0::4])

#using negative index :
    #reverse selection , step size must be negative
print(my_list[-1:6:-1])

print(my_list[-1:-3:-1]) #reverse scanning

print(my_list[1:3:2])

print(f"The sum of all the items is {sum(my_list[1:3])}")

#string as member
my_fruits = [" 250 Apple", "150 Mangoes"]
my_qty = [int(item) for item in my_fruits] #list comprehension
print(f"The sum of all the items is {sum(my_qty)}")


#list operators






