class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Bucket Sort
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1

        buckets = [[] for _ in range(len(nums) + 1)]

        # how to get the hash in numbers
        for num, count in hashmap.items():
            buckets[count].append(num)

        # now we have to travell the bucket and get the elements form them
        temp = []
        for i in range(len(buckets)-1, 0, -1):
            for num in buckets[i]:
                temp.append(num)

        return temp[:k]