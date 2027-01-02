class Solution:
    def prisonAfterNDays(self, cells: list[int], n: int) -> list[int]:
        def next_day(state):
            nxt = [0] * 8
            for i in range(1, 7):
                nxt[i] = 1 if state[i - 1] == state[i + 1] else 0
            return tuple(nxt)

        state = tuple(cells)
        seen = {}
        day = 0

        while day < n:
            if state in seen:
                cycle = day - seen[state]
                remaining = (n - day) % cycle
                for _ in range(remaining):
                    state = next_day(state)
                return list(state)

            seen[state] = day
            state = next_day(state)
            day += 1

        return list(state)