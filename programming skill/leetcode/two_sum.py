class Solution:
    def twoSum(self, nums, target) -> []:
        num_map = {}
        for i, num in enumerate(nums):
            if num in num_map:
                print(num_map[num], i)
                return [num_map[num], i]
            else:
                num_map[target - num] = i

Solution().twoSum([3, 2, 4], 6)