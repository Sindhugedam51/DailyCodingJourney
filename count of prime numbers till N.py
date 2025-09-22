'''Problem Statement:
You are given an integer n. You need to find out the number of prime numbers in the range [1, n] (inclusive). Return the number of prime numbers in the range.



A prime number is a number which has no divisors except, 1 and itself.

Example 1
Input: n = 6

Output: 3



Example 2
Input: n = 10

Output: 4'''

def prime(n):
    counter=0
    for num in range(2,n+1):
        f=0
        for i in range(1,num+1):
            if num%i==0:
                f+=1
        if f==2:
            counter+=1
    return counter
n=int(input())
print(prime(n))        