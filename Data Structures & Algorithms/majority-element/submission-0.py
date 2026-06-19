class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashMap = {}

        for i in range(len(nums)):
            hashMap[nums[i]] = hashMap.get(nums[i], 0) + 1

        highest = 0
        for key in hashMap:
            if hashMap[key] > highest and hashMap[key] > len(nums) / 2:
                highest = key
        
        return highest