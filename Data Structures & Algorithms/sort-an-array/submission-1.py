class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        def merging(nums, l, mid, h):

            temp = [0] * (h - l + 1)

            i = l
            k = 0
            j = mid + 1

            # Merge both halves
            while i <= mid and j <= h:
                if nums[i] <= nums[j]:
                    temp[k] = nums[i]
                    k += 1
                    i += 1
                else:
                    temp[k] = nums[j]
                    j += 1
                    k += 1

            # Remaining left elements
            while i <= mid:
                temp[k] = nums[i]
                k += 1
                i += 1

            # Remaining right elements
            while j <= h:
                temp[k] = nums[j]
                k += 1
                j += 1

            # Copy back to original array
            k = 0
            while k < len(temp):
                nums[l + k] = temp[k]
                k += 1

        def mergsort(nums, l, h):

            # Base condition
            if l >= h:
                return

            mid = (l + h) // 2

            # Break into two parts
            mergsort(nums, l, mid)
            mergsort(nums, mid + 1, h)

            merging(nums, l, mid, h)

        l = 0
        h = len(nums) - 1

        mergsort(nums, l, h)

        return nums