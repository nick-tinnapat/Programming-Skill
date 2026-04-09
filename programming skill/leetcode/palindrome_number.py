class Solution:
    def isPalindrom(self, value: str) -> bool:
        print(str(value) == str(value)[::-1])
    
Solution().isPalindrom('121')
