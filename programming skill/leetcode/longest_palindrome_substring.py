class Solution:
    best_palindrome = ""
    
    @staticmethod
    def is_palindrom(text: str) -> bool:
        return text == text[::-1]
    
    def longestPalindrome(self, s: str) -> str:
        for i in range(len(s)):
            char = s[i]
            next_idx = s.find(char, i+1)
            word = s[i:next_idx+1]
            if self.is_palindrom(word) and len(self.best_palindrome) < len(word):
                self.best_palindrome = word
        return self.best_palindrome
