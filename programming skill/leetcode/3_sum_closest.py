from typing import List


class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        best_result = 1e9
        
        for i in nums:
            for j in nums[nums.index(i)+1:]:
                for k in nums[nums.index(j)+1:]:
                    result = i + j + k
                    if abs(target - result) < best_result:
                        best_result = result
        return best_result
    
Solution().threeSumClosest([2, -1, -2, 3, 5], 7)