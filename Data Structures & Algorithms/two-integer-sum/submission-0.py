class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        cache = {}
        for i in range (len(nums)):
            num2 = target - nums[i]
            if num2 in cache:
                return [cache[num2], i]
            cache[nums[i]] = i