"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        visited=set()
        res_node = Node(node.val)
        oldToNew={node: res_node} 

        def dfs(node, oldToNew, visited):
            if node in visited:
                return
            
            if node in oldToNew:
                copy = oldToNew[node]
            else:
                copy = Node(node.val)
                oldToNew[node]=copy
            visited.add(node)
            for neighbor in node.neighbors:
                if neighbor in oldToNew:
                    copy_neighbor = oldToNew[neighbor]
                else:
                    copy_neighbor = Node(neighbor.val)
                    oldToNew[neighbor] = copy_neighbor
                copy.neighbors.append(copy_neighbor)
                if neighbor not in visited:
                    dfs(neighbor, oldToNew, visited)
        dfs(node, oldToNew, visited)
        return res_node