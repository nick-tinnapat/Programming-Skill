class Solution:
    def reverse(self, x: str) -> int:
        x = str(x)
        sign = '' if x[0].isdigit() else x[0]
        number = ''.join([i for i in x if i.isdigit()])
        answer = f'{sign}{int(number[::-1])}'
        return int(answer)
        
print(Solution().reverse(123))