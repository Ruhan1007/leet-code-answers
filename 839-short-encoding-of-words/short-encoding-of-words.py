class Solution:
    def minimumLengthEncoding(self, words: list[str]) -> int:
        words_set = set(words)
        result = 0
        for word in words:
            for i in range(1, len(word)):
                words_set.discard(word[i:])
        return sum(len(word) + 1 for word in words_set)