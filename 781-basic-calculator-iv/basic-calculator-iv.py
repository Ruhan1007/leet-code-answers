import re
from collections import defaultdict
from typing import List

class Solution:
    def basicCalculatorIV(
        self,
        expression: str,
        evalvars: List[str],
        evalints: List[int]
    ) -> List[str]:

        values = dict(zip(evalvars, evalints))

        tokens = re.findall(r'[a-z]+|\d+|[()+*-]', expression)
        pos = 0

        # Add or subtract two polynomials
        def add(p1, p2, sign=1):
            result = defaultdict(int)

            for term, coeff in p1.items():
                result[term] += coeff

            for term, coeff in p2.items():
                result[term] += sign * coeff

            return {
                term: coeff
                for term, coeff in result.items()
                if coeff != 0
            }

        # Multiply two polynomials
        def multiply(p1, p2):
            result = defaultdict(int)

            for term1, coeff1 in p1.items():
                for term2, coeff2 in p2.items():
                    new_term = tuple(sorted(term1 + term2))
                    result[new_term] += coeff1 * coeff2

            return {
                term: coeff
                for term, coeff in result.items()
                if coeff != 0
            }

        # Parse numbers, variables and parentheses
        def parse_factor():
            nonlocal pos

            token = tokens[pos]

            if token == '(':
                pos += 1
                result = parse_expression()
                pos += 1
                return result

            pos += 1

            if token.isdigit():
                return {(): int(token)}

            if token in values:
                return {(): values[token]}

            return {(token,): 1}

        # Parse multiplication
        def parse_term():
            nonlocal pos

            result = parse_factor()

            while pos < len(tokens) and tokens[pos] == '*':
                pos += 1
                next_factor = parse_factor()
                result = multiply(result, next_factor)

            return result

        # Parse addition and subtraction
        def parse_expression():
            nonlocal pos

            result = parse_term()

            while pos < len(tokens) and tokens[pos] in ('+', '-'):
                operator = tokens[pos]
                pos += 1

                next_term = parse_term()

                if operator == '+':
                    result = add(result, next_term)
                else:
                    result = add(result, next_term, -1)

            return result

        # Evaluate the complete expression
        polynomial = parse_expression()

        # Remove zero-coefficient terms
        polynomial = {
            term: coeff
            for term, coeff in polynomial.items()
            if coeff != 0
        }

        # Sort by degree descending, then lexicographically
        terms = sorted(
            polynomial.items(),
            key=lambda item: (-len(item[0]), item[0])
        )

        # Format the final answer
        answer = []

        for variables, coeff in terms:
            term = str(coeff)

            if variables:
                term += '*' + '*'.join(variables)

            answer.append(term)

        return answer
