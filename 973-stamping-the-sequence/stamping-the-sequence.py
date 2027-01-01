from collections import deque

class Solution:
    def movesToStamp(self, stamp: str, target: str) -> list[int]:
        m, n = len(stamp), len(target)
        if m > n:
            return []

        windows = n - m + 1
        mismatch = [0] * windows
        cover = [[] for _ in range(n)]

        for w in range(windows):
            for j in range(m):
                pos = w + j
                cover[pos].append(w)
                if target[pos] != stamp[j]:
                    mismatch[w] += 1

        queue = deque()
        queued = [False] * windows
        used = [False] * windows

        for w in range(windows):
            if mismatch[w] == 0:
                queue.append(w)
                queued[w] = True

        arr = list(target)
        result = []

        while queue:
            w = queue.popleft()
            if used[w]:
                continue

            has_active = False
            for j in range(m):
                if arr[w + j] != '?':
                    has_active = True
                    break

            if not has_active:
                used[w] = True
                continue

            used[w] = True
            result.append(w)

            for j in range(m):
                pos = w + j
                if arr[pos] != '?':
                    old = arr[pos]
                    arr[pos] = '?'
                    for nw in cover[pos]:
                        if used[nw]:
                            continue
                        off = pos - nw
                        if stamp[off] != old:
                            mismatch[nw] -= 1
                            if mismatch[nw] == 0 and not queued[nw]:
                                queued[nw] = True
                                queue.append(nw)

        if any(ch != '?' for ch in arr):
            return []

        return result[::-1]