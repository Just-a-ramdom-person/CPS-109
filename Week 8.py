# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 15:23:16 2025

@author: USER
"""

def powers(a,b):
    if b == 0:
        return 1
    return a* powers(a,b-1)

print(powers(5,4))



def palindrome(smth):
    if len(smth) == 0 or 1:
        return True
    else:
        if smth[0] != smth[-1]:
            return False
        return palindrome(smth[1:-1])
    
print(palindrome("aibohphobia"))


def suming(aaa):
    if len(aaa) == 1:
        return aaa[0]
    return aaa[0] + suming(aaa[1::])
print(suming([2,4,6]))

