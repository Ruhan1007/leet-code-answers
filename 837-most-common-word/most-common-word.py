class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        banned_set = set(banned)
        words = []
        word = []
        for ch in paragraph.lower():
            if ch.isalpha():
                word.append(ch)
            else:
                if word:
                    words.append(''.join(word))
                    word = []
        if word:
            words.append(''.join(word))
        
        counts = {}
        for w in words:
            if w not in banned_set:
                counts[w] = counts.get(w, 0) + 1
        
        return max(counts, key=counts.get)