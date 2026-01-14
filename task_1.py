import sys
import os
import math

def calculate(x, y):
    result = 0
    for i in range(0, len(x)):
        if x[i] == '=':
            return result + y
        else:
            result += math.pow(x[i], math.factorial(i))
    return result + y