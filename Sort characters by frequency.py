'''Problem Statement:
You are given a string s. Return the array of unique characters, sorted by highest to lowest occurring characters.

If two or more characters have same frequency then arrange them in alphabetic order.

Example 1
Input : s = tree

Output : ['e', 'r', 't']



Example 2
Input : s = raaaajj

Output : ['a' , 'j', 'r']

'''

from collections import Counter
def sort_c(s):
    fre=Counter(s)
    sorted_c=sorted(fre,key=lambda x: (-fre[x], x))
    return sorted_c
s=input()
print(sort_c(s))