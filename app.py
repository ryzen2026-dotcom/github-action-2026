import os, sys
import math
import json

CONSTANT_name = 42

#random change
def CalculateArea(radius, unused_param = 10):
    unused_var = "hello"
    if radius == None:
        return 0
    try:
        area = math.pi * radius ** 2
        if area > 100: print("Large circle"); return area
        else:
            return area
    except:
        print("An error occurred")

class my_class:
    def __init__(self, items=[]):
        self.items = items

    def AddItem(self, item):
        self.items.append(item)
        l = 1
        O = 2
        return l + O

result = CalculateArea(5)
print("Result is: " + str(result))
