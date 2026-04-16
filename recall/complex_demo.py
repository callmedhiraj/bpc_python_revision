# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 18:52:23 2026

@author: LENOVO
"""

a = complex(5, 6)
b = 25 - 3j
print(type(b)) #<class 'complex'>
print(b)
## addition of complex number
x = a + b

#scalar multiply
y = 3.5 * a 
#15+18j
print(abs(y))

c = b # shallow copy
print(f" c here is {c} and their id are {id(c)}")
print(f" b here is {b} and the id is {id(b)}")
#changes in b
b = 3 * b
print(f" c here is {c} and their id are {id(c)}")
print(f" modified b here is {b} and the id is {id(b)}")


import copy as cp
d = cp.deepcopy(b) 
print(f" d here is {d} and their id are {id(d)}")
print(f" b here is {b} and the id is {id(b)}")
b = 5 * b
print(f" d here is {d} and their id are {id(d)}")
print(f" MOdified b here is {b} and the id is {id(b)}")

