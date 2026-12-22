class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = collections.defaultdict(list)
        tickets.sort(reverse = True)
        for u, v in tickets:
            adj[u].append(v)
        
        ans = []
        def dfs(node):
            while len(adj[node]) > 0:
                nxt = adj[node].pop()
                dfs(nxt)
            ans.append(node)
        dfs('JFK')
        return ans[::-1]