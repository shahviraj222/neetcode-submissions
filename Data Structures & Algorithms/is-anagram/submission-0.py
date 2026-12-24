class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        hash=[0]*26

        for i in range(0,len(s)):
            sindex = ord(s[i]) % 26
            tindex = ord(t[i]) % 26
            hash[sindex]+=1
            hash[tindex]-=1

        for num in hash:
            if num != 0:
                return False

        return True
                


