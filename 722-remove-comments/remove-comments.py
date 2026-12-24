
class Solution:
    def removeComments(self, source: List[str]) -> List[str]:
        result = []
        buffer = ""
        in_block = False

        for line in source:
            i = 0

            while i < len(line):
                # Inside a block comment
                if in_block:
                    if line[i:i+2] == "*/":
                        in_block = False
                        i += 2
                    else:
                        i += 1

                # Start of a block comment
                elif line[i:i+2] == "/*":
                    in_block = True
                    i += 2

                # Start of a line comment
                elif line[i:i+2] == "//":
                    break

                # Normal character
                else:
                    buffer += line[i]
                    i += 1

            # Save only if not inside a block comment
            if not in_block and buffer:
                result.append(buffer)
                buffer = ""

        return result
