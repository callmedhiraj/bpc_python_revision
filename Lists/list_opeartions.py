# -*- coding: utf-8 -*-
"""
Created on Sat Mar 28 10:39:57 2026

@author: LENOVO
"""

print(type("XYZ"))
l1 = list("XYZRNZPQZ")

print(type(l1))

l1[1] = "P"
print(l1)
l1.append("R")
print(l1.count('Z')) # how many Z are there

print(f"The values are {l1}")

