class Solution:
    def reverseString(self, s: List[str]) -> None:
        l = len(s)-1
        for i in range(0,l):
            if l == i:
                break
                
            temp = s[i]
            s[i] = s[l]
            s[l] = temp   
            l -=1

        """
        Do not return anything, modify s in-place instead.
        """
        