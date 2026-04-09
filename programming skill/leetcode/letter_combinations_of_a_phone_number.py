from typing import List


class Solution:
    phone_letter = {
        '2': ['a', 'b', 'c'],
        '3': ['d', 'e', 'f'],
        '4': ['g', 'h', 'i'],
        '5': ['j', 'k', 'l'],
        '6': ['m', 'n', 'o'],
        '7': ['p', 'q', 'r', 's'],
        '8': ['t', 'u', 'v'],
        '9': ['w', 'x', 'y', 'z']
    }

    def letterCombinations(self, digits: str) -> List[str]:
        
        if not digits:
            return []
        
        def dynamic_combination(digits, index):

            if len(digits) == index:
                result.append(''.join(combination))
                return
                
            for letter in self.phone_letter[digits[index]]:
                combination.append(letter)
                dynamic_combination(digits, index + 1)
                combination.pop()

        combination, result = [], []
        dynamic_combination(digits, 0)
 
        return result
        
Solution().letterCombinations('23')























            # if index == len(digits):
            #     result.append(''.join(combination))
            #     return

            # for letter in self.phone_letter[digits[index]]:
            #     combination.append(letter)
            #     print(combination, index)
            #     dynamic_combination(digits, index + 1)
            #     combination.pop()
