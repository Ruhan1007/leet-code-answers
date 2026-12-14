class Solution:
    def findRestaurant(self, list1, list2):
        d = {s: i for i, s in enumerate(list1)}
        ans = []
        mn = float('inf')
        for j, s in enumerate(list2):
            if s in d:
                total = d[s] + j
                if total < mn:
                    mn = total
                    ans = [s]
                elif total == mn:
                    ans.append(s)
        return ans