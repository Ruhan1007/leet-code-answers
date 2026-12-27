class Solution:
    def sumOfDistancesInTree(self, n: int, edges: list[list[int]]) -> list[int]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        subtree_size = [1] * n
        dp = [0] * n
        
        def dfs1(node, parent):
            for child in adj[node]:
                if child == parent:
                    continue
                dfs1(child, node)
                subtree_size[node] += subtree_size[child]
                dp[node] += dp[child] + subtree_size[child]
        
        dfs1(0, -1)
        
        result = [0] * n
        result[0] = dp[0]
        
        def dfs2(node, parent):
            for child in adj[node]:
                if child == parent:
                    continue
                result[child] = result[node] - subtree_size[child] + (n - subtree_size[child])
                dfs2(child, node)
        
        dfs2(0, -1)
        return result