from collections import Counter

class Solution:
    def shortestCompletingWord(self, licensePlate, words):
        # Extract letter frequencies from licensePlate
        required = Counter(c.lower() for c in licensePlate if c.isalpha())
        
        # Find shortest valid word (first on ties)
        result = None
        for word in words:
            word_count = Counter(word)
            if all(word_count[ch] >= cnt for ch, cnt in required.items()):
                if result is None or len(word) < len(result):
                    result = word
        
        return result