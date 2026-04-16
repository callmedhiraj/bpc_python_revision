# -*- coding: utf-8 -*-
## read the length
##read the breadth
## calculate the area
## display the area
length = float(input("Enter length: "))
breadth = float(input("Enter Breadth: "))

##calculate the area
area = length * breadth
#display the area{
print(f"The area of a rectangle with length {length} metres and breadth {breadth} metres is {area} sq. metres")
print("The area of a rectangle with length ", length, " metres and breadth ", breadth, " metres is", area, " sq. metres")

print('Area: ', format(area, '.2E'))