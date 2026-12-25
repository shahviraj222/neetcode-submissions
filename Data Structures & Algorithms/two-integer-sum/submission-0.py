class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # use the hashmap instead of hashset
        hash = {}
        for i in range(0,len(nums)):
            remain = abs(target - nums[i])
            if remain in hash:
                return [hash[remain],i]
            hash[nums[i]] = i
            

