'''Problem Statement:
You are given two integers n1 and n2. You need find the Lowest Common Multiple (LCM) of the two given numbers. Return the LCM of the two numbers.



The Lowest Common Multiple (LCM) of two integers is the lowest positive integer that is divisible by both the integers.

Example 1
Input: n1 = 4, n2 = 6

Output: 12

Example 2
Input: n1 = 3, n2 = 5

Output: 15'''

def gcd(l):
    m=l[0]
    n=l[1]
    k=0
    for i in range(min(m,n),0,-1):
        if(m%i==0 and n%i==0):
            k=i
            break
    return k
    
    
    
l=list(map(int,input().split()))
lcm=l[0]*l[1]/gcd(l)
print(int(lcm))