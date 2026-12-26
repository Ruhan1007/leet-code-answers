
class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        morse = [
            ".-", "-...", "-.-.", "-..", ".", "..-.", "--.",
            "....", "..", ".---", "-.-", ".-..", "--", "-.",
            "---", ".--.", "--.-", ".-.", "...", "-", "..-",
            "...-", ".--", "-..-", "-.--", "--.."
        ]

        transformations = set()

        for word in words:
            transformed = ""

            for char in word:
                transformed += morse[ord(char) - ord('a')]

            transformations.add(transformed)

        return len(transformations)
