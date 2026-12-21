"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        visited = {}
        
        def dfs(cur):
            if cur in visited:
                return visited[cur]
            newNode = Node(cur.val)
            visited[cur] = newNode
            for nei in cur.neighbors:
                newNode.neighbors.append(dfs(nei))
            return newNode
        return dfs(node)