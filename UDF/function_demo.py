# -*- coding: utf-8 -*-
"""
Created on Tue Mar 24 20:26:07 2026

@author: LENOVO
"""
def sum_of_two_numbers(num1 = 10, num2 = 20):
    """
    This function reads two integer values and returns their sum

    Parameters
    ----------
    num1 : INT, optional
        DESCRIPTION. The default is 10.
    num2 : INT, optional
        DESCRIPTION. The default is 20.

    Returns
    -------
    INT.

    """
    print(f"The value of num1 is {num1} and num2 is {num2}")
    return num1 + num2

# The function has to be invoked, call
print(sum_of_two_numbers()) #num1 -> 10, num2->20 : default arguments 
print(sum_of_two_numbers(15)) #num1 -> 15, num2->20 : default arguments 
print(sum_of_two_numbers(25, 35)) #num1 -> 10, num2->20 : default arguments 
### positional arguments: 
print(sum_of_two_numbers(num2  = 65, num1 = 35))





