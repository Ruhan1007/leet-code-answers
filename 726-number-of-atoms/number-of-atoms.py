
class Solution:
    def countOfAtoms(self, formula: str) -> str:
        stack = [{}]
        i = 0
        n = len(formula)

        while i < n:
            # Opening parenthesis
            if formula[i] == '(':
                stack.append({})
                i += 1

            # Closing parenthesis
            elif formula[i] == ')':
                curr = stack.pop()
                i += 1

                # Read multiplier after closing parenthesis
                start = i
                while i < n and formula[i].isdigit():
                    i += 1

                multiplier = int(formula[start:i]) if start < i else 1

                # Multiply all atoms inside parentheses
                for atom, count in curr.items():
                    stack[-1][atom] = stack[-1].get(atom, 0) + count * multiplier

            # Element name
            else:
                # Read uppercase and lowercase letters
                start = i
                i += 1

                while i < n and formula[i].islower():
                    i += 1

                atom = formula[start:i]

                # Read element count
                start = i
                while i < n and formula[i].isdigit():
                    i += 1

                count = int(formula[start:i]) if start < i else 1

                stack[-1][atom] = stack[-1].get(atom, 0) + count

        # Generate sorted output
        result = ""

        for atom in sorted(stack[0]):
            result += atom
            if stack[0][atom] > 1:
                result += str(stack[0][atom])

        return result
