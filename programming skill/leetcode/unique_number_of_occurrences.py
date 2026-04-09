from typing import List
from collections import Counter

class Solution:
    
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        count = Counter(arr)
        return len(count.values()) == len(set(count.values()))

Solution().uniqueOccurrences([-3, 0, 1, -3, 1, 1, 1, -3, 10, 0])
