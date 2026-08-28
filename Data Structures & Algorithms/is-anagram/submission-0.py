class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letter_s = {}
        letter_t = {}

        for letter in s:
            letter_s[letter] = letter_s.get(letter, 0) + 1
        for letter in t:
            letter_t[letter] = letter_t.get(letter, 0) + 1

        if len(s) != len(t):
            return False
        else:
            if letter_s.items() != letter_t.items():
                return False
            else:
                return True

                
            
