from typing import List


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        merge_list = sorted(nums1 + nums2)
        if len(merge_list) % 2 == 0:
            return (merge_list[len(merge_list) // 2 - 1] + merge_list[len(merge_list) // 2]) / 2
        else:
            return merge_list[len(merge_list) // 2]
    
Solution.findMedianSortedArrays(Solution, [1, 3], [2])