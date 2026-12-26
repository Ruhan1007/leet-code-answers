class Solution:
    def numMatchingSubseq(self, s: str, words: list[str]) -> int:
        from collections import defaultdict, deque
        positions = defaultdict(list)
        for i, ch in enumerate(s):
            positions[ch].append(i)
        
        waiting = defaultdict(list)
        for w in words:
            waiting[w[0]].append(w)
        
        count = 0
        for ch in s:
            if ch not in waiting:
                continue
            current = waiting[ch]
            waiting[ch] = []
            for word in current:
                if len(word) == 1:
                    count += 1
                else:
                    waiting[word[1]].append(word[1:])
        return count