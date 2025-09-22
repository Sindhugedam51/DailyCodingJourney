'''Problem Statement:
Given two strings s and goal, return true if and only if s can become goal after some number of shifts on s.

A shift on s consists of moving the leftmost character of s to the rightmost position.

For example, if s = "abcde", then it will be "bcdea" after one shift.

Example 1
Input : s = "abcde" , goal = "cdeab"

Output : True

Explanation : After performing 2 shifts we can achieve the goal string from string s.

After first shift the string s is => bcdea

After second shift the string s is => cdeab.

Example 2
Input : s = "abcde" , goal = "adeac"

Output : False

Explanation : Any number of shift operations cannot convert string s to string goal.'''


def can_s(s,goal):
    if len(s)!=len(goal):
        return False
    return goal in (s+s)
s,goal=map(str,input().split())
if can_s(s,goal):
    print("True")
else:
    print("False")