# -*- coding: utf-8 -*-
"""
Created on Sat Mar 28 08:18:57 2026

@author: LENOVO
"""

class Employee:
    def show(self):
        """
        This method shows the id of the object to validate

        Returns
        -------
        None.

        """
        print(id(self))
        pass
    
    def __init__(self,**kwargs):
        """
        This is constructor must be placed if parametrized 
        constructor is used

        Returns
        -------
        None.

        """
        for key, value in kwargs.items():
            print(f"{key}=>{value}")
        return
    
## lets create few objects differently
##without the args
e1 = Employee()
##see info
print(id(e1))
e1.show()

##with args
e2 = Employee(name="Ramesh", salary=85000)
print(id(e2))
e2.show()