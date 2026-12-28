class Solution:
    def reverseString(self, s: List[str]) -> None:
        p = len(s)-1
        for i in range(0,p):
            if p == i:
                break
                
            temp = s[i]
            s[i] = s[p]
            s[p] = temp   
            p -=1    #if taking two pointer update that also

        """
        Do not return anything, modify s in-place instead.
        """
        