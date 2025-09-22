'''Problem Statement:
Given an array arr of n elements. The task is to reverse the given array. The reversal of array should be inplace.

Example 1
Input: n=5

arr = 1 2 3 4 5
Output: [5,4,3,2,1]
Example 2
Input: n=6
arr = 1 2 1 1 5 1
Output: [1,5,1,1,2,1]
'''


n=int(input())
arr=list(map(int,input().split()))
a=[]
if n>0:
    for ele in reversed(arr):
        a.append(ele)
    print(a)