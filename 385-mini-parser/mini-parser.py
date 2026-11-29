class Solution:
    def deserialize(self, s: str) -> NestedInteger:
        if s[0] != '[':
            return NestedInteger(int(s))

        stack = []
        num = ""

        for ch in s:
            if ch == '[':
                stack.append(NestedInteger())

            elif ch in '-0123456789':
                num += ch

            elif ch in ',]':
                if num:
                    stack[-1].add(NestedInteger(int(num)))
                    num = ""

                if ch == ']':
                    node = stack.pop()

                    if stack:
                        stack[-1].add(node)
                    else:
                        return node