class Solution:
    def lengthLongestPath(self, input: str) -> int:
        lengths = {0: 0}
        result = 0

        for line in input.split('\n'):
            depth = line.count('\t')
            name = line.lstrip('\t')

            if '.' in name:
                result = max(result, lengths[depth] + len(name))
            else:
                lengths[depth + 1] = lengths[depth] + len(name) + 1

        return result