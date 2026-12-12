class Solution:
    def findOrder(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = collections.defaultdict(list)
        starts = set([i for i in range(n)])
        for u, v in edges:
            adj[u].append(v)
            if v in starts:
                starts.remove(v)

        ans = []; S = set()
        def dfs(node):
            while len(adj[node]) > 0:
                need = adj[node].pop()
                if need in path:

                    return False
                path.add(need)
                if not dfs(need):
                    return False
                path.remove(need)
            if node not in S:
                ans.append(node)
                S.add(node)
            return True
       
        for i in starts:
            path = set()
            if not dfs(i):
                return []
        return ans