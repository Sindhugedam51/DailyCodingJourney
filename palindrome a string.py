'''Problem Statement:
You are given a string s. Return true if the string is palindrome, otherwise false. A string is called palindrome if it reads the same forward and backward.

Example 1
Input : s = "hannah"

Output : True



Example 2
Input : s = "aabbaaa"

Output : False'''

s=input()
plain=s[::-1]
if s == plain:
    print("True")
else:
    print("False")