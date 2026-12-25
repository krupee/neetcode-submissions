class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        r = {}
        for i in range(0, len(nums)):
            if (nums[i] in r):
                return [r[nums[i]], i]
            r[target - nums[i]] = i
        





        