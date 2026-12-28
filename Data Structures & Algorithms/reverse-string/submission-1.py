class Solution:
    def reverseString(self, s: List[str]) -> None:
        l = len(s)
        # python ma range fucntion last digit ne include na kare
        for i in range(0,l):
            if l == i:
                break
                
            temp = s[i]
            s[i] = s[l]
            s[l] = temp   
            l -=1    #if taking two pointer update that also

        """
        Do not return anything, modify s in-place instead.
        """
        