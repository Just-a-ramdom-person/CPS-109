# -*- coding: utf-8 -*-
"""
Created on Wed Nov  5 09:38:13 2025

@author: USER
"""

def rlen(items):
    
    if not items:
        return 0
    else:
        return 1 + rlen(items[1:])

print(rlen([1,2,3,4,5,6,7,8,9]))