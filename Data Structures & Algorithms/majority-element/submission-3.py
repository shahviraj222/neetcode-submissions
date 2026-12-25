class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # more then floor of n/2. so here we can apply the more
        # Boyer–Moore Majority Vote Algorithm
        vote = 1
        candidate = nums[0]
        for i in range(1,len(nums)):
            if candidate == nums[i]:
                vote+=1
            else:
                if vote == 0:
                    candidate = nums[i]
                    vote = 1
                else:
                    vote-=1    
        return candidate