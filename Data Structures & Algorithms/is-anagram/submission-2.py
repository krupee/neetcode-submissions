class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = {}
        
        # Count chars in s
        for letter in s:
            letters[letter] = letters.get(letter, 0) + 1
        
        # Subtract using chars in t
        for letter in t:
            if letter not in letters:
                return False
            letters[letter] -= 1
            if letters[letter] == 0:
                del letters[letter]   # ✅ remove empty entry
            elif letters[letter] < 0:
                return False
        
        # ✅ if empty, it's a perfect match
        return len(letters) == 0
