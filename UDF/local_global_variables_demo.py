# -*- coding: utf-8 -*-
"""
Created on Tue Mar 24 20:45:44 2026

@author: LENOVO
"""
import math as m

def my_sine(angle=m.pi/6):
    print(f"The value of sine {angle} is 0.5")
    

COLLEGE_NAME = "BPC" ## global scope

def get_college_name():
    #4.
    if 10>5:
        global COLLEGE_NAME
        COLLEGE_NAME = "BIRGUNJ PUBLIC COLLEGE"
        #5.
        print(COLLEGE_NAME)
        #scope ends here for the if statment
        
#1. statemnt   : BPC    
print(COLLEGE_NAME) #local scope: within the function
    
   


#2control comes here
if __name__=="__main__":
    #3 calls the function
  get_college_name()
  #6.
  print(COLLEGE_NAME) #BIRGUNJ PUBLIC COLLEGE