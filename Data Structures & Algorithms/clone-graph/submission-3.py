"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        mp = {None : None}
        def dfs(node, prev):
            if node in mp:
                return mp[node]

            ans = Node(node.val)
            mp[node] = ans
            for nei in node.neighbors:
                ans.neighbors.append(dfs(nei, node))
            return ans
        return dfs(node, -1)

            