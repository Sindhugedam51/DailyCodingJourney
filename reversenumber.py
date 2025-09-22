'''Problem Statement:
You are given an integer n. Return the integer formed by placing the digits of n in reverse order.

Example 1
Input: n = 25

Output: 52

Example 2
Input: n = 123

Output: 321'''

n=int(input())
rev=0
while n>0:
    rem=n%10
    rev=(rev*10)+rem
    n//=10
print(rev)