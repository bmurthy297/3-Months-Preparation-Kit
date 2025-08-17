# Plus Minus : https://www.hackerrank.com/challenges/three-month-preparation-kit-plus-minus/problem

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'plusMinus' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def plusMinus(arr):
    # Write your code here
    positive = 0
    negative = 0  
    zero = 0
    for a in arr:
        if a > 0:
            positive += 1
        elif a < 0:
            negative += 1
        else:
            zero += 1

    arr_length = len(arr)

    print("{:.6f}".format(positive/arr_length))
    print("{:.6f}".format(negative/arr_length))
    print("{:.6f}".format(zero/arr_length))

if __name__ == '__main__':
    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    plusMinus(arr)
