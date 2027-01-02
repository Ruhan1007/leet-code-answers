class Solution:
    def tallestBillboard(self, rods: list[int]) -> int:
        dp = {0: 0}

        for x in rods:
            ndp = dict(dp)
            for diff, longer in dp.items():
                nd = diff + x
                nl = longer + x
                if nl > ndp.get(nd, -1):
                    ndp[nd] = nl

                shorter = longer - diff
                ns = shorter + x
                if ns <= longer:
                    nd = longer - ns
                    nl = longer
                else:
                    nd = ns - longer
                    nl = ns
                if nl > ndp.get(nd, -1):
                    ndp[nd] = nl

            dp = ndp

        return dp.get(0, 0)