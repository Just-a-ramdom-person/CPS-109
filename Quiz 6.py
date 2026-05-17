# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 09:16:28 2025

@author: USER
"""
def is_prime(n):
    count = 0
    for i in range(2,n//2):
        if n%i == 0:
            count += 1
    if count == 0:
        return True
    else:
        return False

print(is_prime(55))