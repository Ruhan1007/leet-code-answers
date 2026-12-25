class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        def flipAll(state):
            return [not b for b in state]

        def flipEven(state):
            return [not b if (i + 1) % 2 == 0 else b for i, b in enumerate(state)]

        def flipOdd(state):
            return [not b if (i + 1) % 2 == 1 else b for i, b in enumerate(state)]

        def flip3k1(state):
            return [not b if (i + 1) % 3 == 1 else b for i, b in enumerate(state)]

        initial = [True] * n
        buttons = [flipAll, flipEven, flipOdd, flip3k1]

        reachable = set()
        for mask in range(16):
            ones = bin(mask).count("1")
            if ones <= presses and (presses - ones) % 2 == 0:
                reachable.add(mask)

        seen = set()
        for mask in reachable:
            state = initial[:]
            for i in range(4):
                if (mask >> i) & 1:
                    state = buttons[i](state)
            seen.add(tuple(state))

        return len(seen)