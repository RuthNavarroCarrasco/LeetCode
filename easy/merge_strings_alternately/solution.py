class Solution:
    def isEnglish(self, word: str) -> bool:
        try:
            word.encode(encoding='utf-8').decode('ascii')
        except UnicodeDecodeError:
            return False
        else:
            return True
    
    def validateWordLength(self, word: str) -> bool:
        if len(word) < 1 or len(word) > 100:
            return False
        return True

    def mergeAlternately(self, word1: str, word2: str) -> str:
        passedConstraint = self.isEnglish(word1)
        passedConstraint = self.isEnglish(word2)
        passedConstraint = self.validateWordLength(word1)
        passedConstraint = self.validateWordLength(word2)
        if not passedConstraint:
            raise ValueError("The given arguments do not pass the given requirements")
            return ""
        result = ""
        for letter1, letter2 in zip(word1, word2):
            result += letter1 + letter2
            word1, word2 = word1[1:], word2[1:]
        return result + word1 + word2
        

sol = Solution()
print(sol.mergeAlternately("defijkf", "abc"))