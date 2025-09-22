'''Problem Statement:
Given an array arr of size n, the task is to check if the given array is sorted in (ascending / Increasing / Non-decreasing) order. If the array is sorted then return True, else return False.

Example 1
Input: n = 5

arr = 1 2 3 4 5



Output: True

Example 2
Input: n = 5

arr = 5 4 6 7 8



Output: False'''

def is_sort(arr):
    for i in range(1,len(arr)):
        if arr[i]<arr[i-1]:
            return False
    return True
n=int(input())
arr=list(map(int,input().split()))
print(is_sort(arr))