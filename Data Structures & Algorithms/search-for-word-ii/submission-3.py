class TrieNode:
    def __init__(self):
        self.child = {}
        self.end = None
class Solution:
    def findWords(self, grid: List[List[str]], words: List[str]) -> List[str]:
        m, n = len(grid), len(grid[0])
        root = TrieNode()
        for i, w in enumerate(words):
            cur = root
            for x in w:
                if x not in cur.child:
                    cur.child[x] = TrieNode()
                cur = cur.child[x]
            cur.end = i

        d = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        self.ans = set()
        def dfs(r, c, cur):
            if cur.end is not None:
                self.ans.add(words[cur.end])
           
            for dr, dc in d:
                nr, nc = dr + r, dc + c
                if (0 <= nr < m and 0 <= nc < n and 
                grid[nr][nc] in cur.child and (nr, nc) not in visit):
                    visit.add((nr, nc))
                    dfs(nr, nc, cur.child[grid[nr][nc]])
                    visit.remove((nr, nc))
          
        for r in range(m):
            for c in range(n):
                if grid[r][c] in root.child:
                    visit = {(r, c)}
                    dfs(r, c, root.child[grid[r][c]])
        
        return list(self.ans)