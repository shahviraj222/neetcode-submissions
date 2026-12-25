class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if len(nums) <= 1:
            return 0
        pos = 0
        k = 0
        for i in range(0,len(nums)):
            if nums[i] != val:
                nums[pos] = nums[i]
                pos+=1
                k+=1
        return k        

