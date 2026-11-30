class Solution:
    def firstUniqChar(self, s: str) -> int:

        if len(s) == 1:
            return 0
        x = {}

        for i in range(len(s)):
            if s[i] in x.keys():
                x[s[i]][1] +=1 # l : [2, 22]
            else:
                x[s[i]] = [i,1]
        z = len(s)
        for char in x:
            if x[char][1] == 1:
                z = min(z, x[char][0])
        
        if z != len(s):
            return z
        else: 
            return -1

  
        