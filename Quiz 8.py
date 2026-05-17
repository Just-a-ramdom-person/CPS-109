# -*- coding: utf-8 -*-
"""
Created on Wed Nov 12 09:42:59 2025

@author: USER
"""

def next_item(smth):
    
    try:
        return next(smth)
    except StopIteration:
        return None
    
a = iter([1,2,3,4])
print(next_item(iter(a)))
print(next_item(iter(a)))
print(next_item(iter(a)))
print(next_item(iter(a)))
print(next_item(iter(a)))
print(next_item(iter(a)))
