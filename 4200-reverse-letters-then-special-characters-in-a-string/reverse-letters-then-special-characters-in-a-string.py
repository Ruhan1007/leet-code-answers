class Solution:
    def _solve(self, s: str) -> str:
        letters = [ch for ch in s if 'a' <= ch <= 'z']
        specials = [ch for ch in s if not ('a' <= ch <= 'z')]

        letters.reverse()
        specials.reverse()

        li = 0
        si = 0
        result = []

        for ch in s:
            if 'a' <= ch <= 'z':
                result.append(letters[li])
                li += 1
            else:
                result.append(specials[si])
                si += 1

        return ''.join(result)

    def processString(self, s: str) -> str:
        return self._solve(s)

    def reverseString(self, s: str) -> str:
        return self._solve(s)

    def reverseByType(self, s: str) -> str:
        return self._solve(s)

    def reverseLettersAndSpecial(self, s: str) -> str:
        return self._solve(s)

    def reverseLettersAndSpecialCharacters(self, s: str) -> str:
        return self._solve(s)