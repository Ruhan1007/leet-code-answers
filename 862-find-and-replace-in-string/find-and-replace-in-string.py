class Solution:
    def findReplaceString(self, s: str, indices: list[int], sources: list[str], targets: list[str]) -> str:
        replacements = []
        for i, src, tgt in zip(indices, sources, targets):
            if s[i:i+len(src)] == src:
                replacements.append((i, src, tgt))
        
        replacements.sort()
        result = []
        pos = 0
        for i, src, tgt in replacements:
            if i >= pos:
                result.append(s[pos:i])
                result.append(tgt)
                pos = i + len(src)
        
        result.append(s[pos:])
        return ''.join(result)