class Solution:
    def longestValidParentheses(self, s: str) -> int:
        size = 0
        pattern_l, pattern_r = [], []
        for index, char in enumerate(s):
            if char == '(':
                pattern_l.append(index)
            elif char == ')':
                pattern_r.append(index)
        
        if not pattern_l or not pattern_r:
            return 0
        
        min_arr, max_arr = (pattern_r, pattern_l) if len(pattern_l) > len(pattern_r) else (pattern_l, pattern_r)

        for x in min_arr:
            val = x - 1
            if val in max_arr:
                size += 2
                
        return size

Solution().longestValidParentheses("((()(()")