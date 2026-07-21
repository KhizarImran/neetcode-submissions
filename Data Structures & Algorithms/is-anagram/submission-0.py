class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts1 = {}
        counts2 = {}

        for letter in s:
            if letter in counts1:
                counts1[letter] += 1
            else:
                counts1[letter] = 1
        
        for letter in t:
            if letter in counts2:
                counts2[letter] += 1
            else:
                counts2[letter] = 1

        if counts1 == counts2:
            return True
        else:
            return False
        