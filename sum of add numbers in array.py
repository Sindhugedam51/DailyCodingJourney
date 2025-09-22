'''Problem Statement:
Given an array of n elements. The task is to return the Sum of the number of odd in the array.

Example 1
Input: n=5,

array = 1 2 3 4 5



Output: 9 

Example 2
Input: n=6

array = 1 2 1 1 5 1



Output: 9
'''

n=int(input())
array=list(map(int,input().split()))
if len(array)!=n:
    print("Error")
else:
    odd_sum=0
    for num in array:
        if num%2!=0:
            odd_sum+=num
    print(odd_sum)    