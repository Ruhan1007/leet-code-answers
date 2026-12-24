
class Solution:
    def longestWord(self, words: List[str]) -> str:
        words.sort()

        word_set = set()
        ans = ""

        for word in words:
            if len(word) == 1 or word[:-1] in word_set:
                word_set.add(word)

                if len(word) > len(ans):
                    ans = word

        return ans
