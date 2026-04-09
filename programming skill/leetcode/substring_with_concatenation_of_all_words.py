from typing import List


class Solution:
    
    @staticmethod
    def find_all_occurrences_loop(s: str, words: List[str]) -> List[int]:
        indices = {}
        
        for word in words:
            i = s.find(word)
            
            while i != -1:
                indices[i] = word
                i = s.find(word, i + 1)
        return indices

    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        indices = self.find_all_occurrences_loop(s, words)
        sub_string = dict(sorted(indices.items()))
        
        answer, data = [], []
        base_index, size = None, 0

        for k, v in sub_string.items():
            base_index = k
            data = [v]
            size = 1
            
            for x, y in sub_string.items():
                if x <= k:
                    continue
                
                if y not in data:
                    size += 1
                    data.append(y)
                else:
                    break
                
                if size == len(words):
                    answer.append(base_index)
                    break
        return answer
    
print(Solution().findSubstring("barfoofoobarthefoobarman", ["bar","foo","the"]))