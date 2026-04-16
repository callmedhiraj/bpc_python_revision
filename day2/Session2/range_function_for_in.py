# -*- coding: utf-8 -*-
"""
Created on Sat Mar 21 20:57:44 2026

@author: LENOVO
"""
l1 = list(range(0, 5))
print(l1)# 0, 1, 2, 3, 4


### range(start, end [, step_size])
for item in range(150,100,-1):
    print(item)
    
    
for i in range(0, 3):
    for j in range(0,3):
        if( j > i):
            print(" ", end = "")
        else:
            print("* ", end = "")
    print(" ")