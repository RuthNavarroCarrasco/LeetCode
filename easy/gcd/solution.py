from math import gcd


class Solution:
    def isEnglish(self, str1: str, str2: str) -> str:
        return (str1.isascii() and str1.isupper()) and (str2.isascii() and str2.isupper())
    

    def validateWordLength(self, str1: str, str2: str) -> str:
        return (1 <= len(str1) <= 1000) and (1 <= len(str2) <= 1000)

    def gcdOfStrings(self, str1: str, str2: str) -> str:
        constraintsPassed = (self.isEnglish(str1, str2) and self.validateWordLength(str1, str2))
        if not constraintsPassed:
            raise ValueError("Strings do not meet the requirements")
        if str1 + str2 != str2 + str1:
            return ""
        length = gcd(len(str1), len(str2))
        return str1[:length]
        
sol = Solution()
print(sol.gcdOfStrings("OABCS", "ABC"))