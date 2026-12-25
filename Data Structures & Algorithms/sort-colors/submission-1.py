class Solution:
    def sortColors(self, nums: List[int]) -> None:
        # sorting also useful algorithgm
        count_zero = 0
        count_one = 0

        for num in nums:
            if num == 0:
                count_zero += 1
            elif num == 1:
                count_one += 1

        count_two = len(nums) - count_zero - count_one

        nums[:] = [0] * count_zero + [1] * count_one + [2] * count_two