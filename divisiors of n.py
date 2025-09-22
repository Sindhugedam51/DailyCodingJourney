'''Problem Statement:
You are given an integer n. You need to find all the divisors of n. Return all the divisors of n as an array or list in a sorted order.



A number which completely divides another number is called it's divisor.

Example 1
Input: n = 6

Output = [1, 2, 3, 6]



Example 2
Input: n = 8

Output: [1, 2, 4, 8]'''

n=int(input())
new_list=[]
for i in range(1,n+1):
    if(n%i==0):
        new_list.append(i)
print(new_list)