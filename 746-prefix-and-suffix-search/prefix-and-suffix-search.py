class WordFilter:
    def __init__(self, words):
        self.map = {}
        for idx, word in enumerate(words):
            n = len(word)
            for i in range(n + 1):
                for j in range(n + 1):
                    key = word[:i] + "#" + word[j:]
                    self.map[key] = idx
    
    def f(self, pref, suff):
        return self.map.get(pref + "#" + suff, -1)