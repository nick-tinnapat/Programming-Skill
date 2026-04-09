class Solution:
    def maxArea(self, height: list[int]) -> int:
        maxArea = 0
        
        for i in range(len(height)):
            for j in range(i + 1, len(height)):
                area = min(height[i], height[j]) * (j - i)
                maxArea = max(maxArea, area)
        
        return maxArea