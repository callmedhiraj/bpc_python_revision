# -*- coding: utf-8 -*-
"""
Created on Tue Mar 24 21:14:27 2026

@author: LENOVO
"""

def result_sum_diff(num1 = 10, num2 = 20):
    return (num1 +num2), (num1-num2)


#call the funciton
sum1, diff1 = result_sum_diff(35, 25)

print(f"The results are {sum1}, {diff1}")