class Solution:
    def getImportance(self, employees: List['Employee'], id: int) -> int:
        mp = {e.id: e for e in employees}
        
        def dfs(i):
            emp = mp[i]
            return emp.importance + sum(dfs(sub) for sub in emp.subordinates)
        
        return dfs(id)