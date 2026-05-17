# -*- coding: utf-8 -*-
"""
Created on Tue Oct 28 13:32:46 2025

@author: USER
"""

def fact(n):
    if n < 1:
        return 1
    return n*fact(n-1)

print(fact(10))

facto = 1
a = 5
for i in range(1,a+1):
    facto *= i

print(facto)


def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)

print(fib(10))