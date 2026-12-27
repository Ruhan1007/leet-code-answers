class Solution:
    def findSecretWord(self, words: list[str], master: 'Master') -> None:
        def match(a, b):
            return sum(ca == cb for ca, cb in zip(a, b))
        
        candidates = words[:]
        while candidates:
            best = None
            best_score = float('inf')
            for w in candidates:
                groups = {}
                for other in candidates:
                    s = match(w, other)
                    groups[s] = groups.get(s, 0) + 1
                max_group = max(groups.values())
                if max_group < best_score:
                    best_score = max_group
                    best = w
            score = master.guess(best)
            if score == 6:
                return
            candidates = [w for w in candidates if match(w, best) == score]