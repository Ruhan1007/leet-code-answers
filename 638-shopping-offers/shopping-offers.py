class Solution:
    def shoppingOffers(self, price, special, needs):
        from functools import lru_cache

        offers=[]
        for offer in special:
            if sum(offer[:-1])>0 and offer[-1]<sum(offer[i]*price[i] for i in range(len(price))):
                offers.append(offer)

        @lru_cache(None)
        def dfs(rem):
            cost=sum(rem[i]*price[i] for i in range(len(price)))
            for offer in offers:
                new=tuple(rem[i]-offer[i] for i in range(len(price)))
                if min(new)>=0:
                    cost=min(cost,offer[-1]+dfs(new))
            return cost

        return dfs(tuple(needs))