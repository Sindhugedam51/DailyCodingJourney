'''Problem Statement:
Given a string s, representing a large integer, the task is to return the largest-valued odd integer (as a string) that is a substring of the given string s.

The number returned should not have leading zero's. But the given input string may have leading zero.

Example 1
Input : s = 5347

Output : 5347

Example 2
Input : s = 0214638

Output : 21463'''

def large(s):
    n=len(s)
    max_odd=-1
    for i in range(n):
        for j in range(i+1,n+1):
            substring=s[i:j].lstrip('0')
            if substring and int(substring[-1])%2==1:
                max_odd=max(max_odd,int(substring))
    return str(max_odd) if max_odd!=-1 else ""
s=input()
print(large(s))