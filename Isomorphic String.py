'''Problem Statement:
Given two strings s and t, determine if they are isomorphic. Two strings s and t are isomorphic if the characters in s can be replaced to get t.



All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters may map to the same character, but a character may map to itself.

Example 1
Input : s = egg, t = add

Output : True

Explanation : The 'e' in string s can be replaced with 'a' of string t.

The 'g' in string s can be replaced with 'd' of t.

Hence all characters in s can be replaced to get t.

Example 2
Input : s = apple , t = bbnbm

Output : False

Explanation : The 'a' in string s can be replaced with 'n' of string t.

The 'p' in string s can be replaced by 'b' of string t.

The 'l' in string s can be replaced by 'm' of string t.

The 'e' in string s cannot be replaced by any character of string t as all the characters in string t are already mapped.

Hence all characters in s cannot be replaced to get t.'''


def is_s(s,t):
    if len(s)!=len(t):
        return False
    map_s={}
    map_t={}
    for char_s,char_t in zip(s,t):
        if char_s in map_s:
            if map_s[char_s]!=char_t:
                return False
        else:
            map_s[char_s]=char_t
        if char_t in map_t:
            if map_t[char_t]!=char_s:
                return False
        else:
            map_t[char_t]=char_s
    return True
s,t=map(str,input().split())
if is_s(s,t):
    print("True")
else:
    print("False")