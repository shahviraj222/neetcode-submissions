class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        n =len(nums)
        ans = [None]*(2*n)
        for i in range(0,2*n):
            if i < n-1:
                ans[i] = nums[i]
            else:
                ans[i] = nums[i-n]
        return ans

