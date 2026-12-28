class Solution:
    def isPalindrome(self, s: str) -> bool:

        # a-z, A-Z, or Unicode letters
        temp = ""
        s = s.lower()
        result = ""

        for c in s:
            if c.isalnum():
                result += c

        # reverse
        for i in range(len(result)-1, -1, -1):
            temp += result[i]

        if temp == result:
            return True

        return False