class Solution:
    def findWords(self, words: List[str]) -> List[str]:
        rows = [
            set("qwertyuiop"),
            set("asdfghjkl"),
            set("zxcvbnm")
        ]

        result = []

        for word in words:
            w = word.lower()
            if any(set(w).issubset(row) for row in rows):
                result.append(word)

        return result
