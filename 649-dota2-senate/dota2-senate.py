
class Solution:
    def predictPartyVictory(self, senate):
        from collections import deque
        r=deque()
        d=deque()
        n=len(senate)

        for i,c in enumerate(senate):
            if c=='R':
                r.append(i)
            else:
                d.append(i)

        while r and d:
            ri=r.popleft()
            di=d.popleft()
            if ri<di:
                r.append(ri+n)
            else:
                d.append(di+n)

        return "Radiant" if r else "Dire"
