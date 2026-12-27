class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        countS = {}
        for i in range(len(s)):
            countS[s[i]] = countS.get(s[i],0) + 1

        for char in t:
            if char in countS:
                countS[char] = countS.get(char) - 1

            if countS.get(char) == 0:
                del countS[char]
        return len(countS) == 0