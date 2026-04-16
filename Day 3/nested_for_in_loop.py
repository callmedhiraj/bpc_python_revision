# -*- coding: utf-8 -*-
"""
Created on Sun Mar 22 20:39:13 2026

@author: LENOVO
"""
# =============================================================================
# for i in range(0, 5):
#     for j in range(0, i+1):
#         print(f"{i * j} ", end="")
#     print(" ")
# 
# =============================================================================
for i in range(0, 5):
    if i == 3:
            continue
    for j in range(0, 3):       
        print(f"{i * j} ", end="")
    print(" ")
