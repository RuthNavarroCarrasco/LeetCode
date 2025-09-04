from itertools import zip_longest

class Solution:
    def isEnglish(self, word: str) -> bool:
        return word.isascii() and word.islower()

    def validateWordLength(self, word: str) -> bool:
        return 1 <= len(word) <= 100

    def mergeAlternately(self, word1: str, word2: str) -> str:
        passedConstraint = (
            self.isEnglish(word1) and
            self.isEnglish(word2) and
            self.validateWordLength(word1) and
            self.validateWordLength(word2)
        )
        if not passedConstraint:
            raise ValueError("The given arguments do not pass the given requirements")

        parts = []
        for a, b in zip_longest(word1, word2, fillvalue=""):
            parts.append(a)
            parts.append(b)
        return "".join(parts)

sol = Solution()
print(sol.mergeAlternately("defijkf", "abc")) 