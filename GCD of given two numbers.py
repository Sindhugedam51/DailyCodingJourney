'''Problem Statement:
You are given two integers n1 and n2. You need find the Greatest Common Divisor (GCD) of the two given numbers. Return the GCD of the two numbers.



The Greatest Common Divisor (GCD) of two integers is the largest positive integer that divides both of the integers.

Note:-Take the input in single line

Example 1
Input: n1 = 4, n2 = 6

Output: 2



Example 2
Input: n1 = 9, n2 = 8

Output: 1'''
import math
def fid(a,b):
    a=math.gcd(a,b)
    return a
a,b=map(int,input().split())
print(fid(a,b))