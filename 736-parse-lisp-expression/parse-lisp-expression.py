class Solution:
    def evaluate(self, expression: str) -> int:
        self.tokens = expression.replace('(', ' ( ').replace(')', ' ) ').split()
        self.pos = 0
        self.scopes = [{}]  # stack of dicts; innermost is last
        return self._parse()

    def _parse(self) -> int:
        tok = self.tokens[self.pos]

        if tok != '(':
            self.pos += 1
            if tok.lstrip('-').isdigit():
                return int(tok)
            for scope in reversed(self.scopes):
                if tok in scope:
                    return scope[tok]
            raise ValueError(f"Unbound variable: {tok}")

        self.pos += 1  # consume '('
        op = self.tokens[self.pos]
        self.pos += 1

        if op == 'let':
            self.scopes.append({})
            while True:
                nxt = self.tokens[self.pos]
                if nxt == '(' or nxt == ')':
                    break  # body is a compound expression
                # nxt is a bare token; if the token after it is ')',
                # then nxt is the body expression, not a binding variable.
                if self.tokens[self.pos + 1] == ')':
                    break
                var = nxt
                self.pos += 1
                val = self._parse()
                self.scopes[-1][var] = val
            result = self._parse()  # body expression
            self.scopes.pop()
            self.pos += 1  # consume ')'
            return result

        if op == 'add':
            a = self._parse()
            b = self._parse()
            self.pos += 1  # consume ')'
            return a + b

        if op == 'mult':
            a = self._parse()
            b = self._parse()
            self.pos += 1  # consume ')'
            return a * b

        raise ValueError(f"Unknown operator: {op}")