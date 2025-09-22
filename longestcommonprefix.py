'''Problem Statement:
Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".

Example 1
Input : str = flowers flow fly flight

Output : fl

Example 2
Input : str = dog cat animal monkey

Output : ""  '''

def log(strp):
    if not strp:
        return ""
    strp.sort()
    fi=strp[0]
    la=strp[-1]
    commo=""
    for i in range(min(len(fi),len(la))):
        if fi[i]==la[i]:
            commo+=fi[i]
        else:
            break
    return commo
strp=list(map(str,input().split()))
print(log(strp))