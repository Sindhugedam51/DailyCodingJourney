'''
Problem Statement:
Given an integer age, print on the screen:

Adult if age >= 18
Teen if age < 18
Do not change the case of any letter in "Adult" and "Teen" while printing the answer.

Example 1
Input: age = 19

Output: Adult



Example 2
Input: age = 7

Output: Teen
'''
age=int(input())
if age>=18:
     print("Adult")
else:
    print("Teen")