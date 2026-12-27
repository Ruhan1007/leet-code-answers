class Solution:
    def expressiveWords(self, s: str, words: list[str]) -> int:
        def get_groups(t):
            groups = []
            i = 0
            while i < len(t):
                j = i
                while j < len(t) and t[j] == t[i]:
                    j += 1
                groups.append((t[i], j - i))
                i = j
            return groups
        
        s_groups = get_groups(s)
        count = 0
        
        for word in words:
            w_groups = get_groups(word)
            if len(w_groups) != len(s_groups):
                continue
            
            valid = True
            for (sc, scnt), (wc, wcnt) in zip(s_groups, w_groups):
                if sc != wc:
                    valid = False
                    break
                if scnt < wcnt:
                    valid = False
                    break
                if scnt != wcnt and scnt < 3:
                    valid = False
                    break
            
            if valid:
                count += 1
        
        return count