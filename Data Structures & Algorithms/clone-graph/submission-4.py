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
        oldToNew = {}
        visited = set() 
        headNode = Node(node.val)
        oldToNew[node.val] = headNode 
        def dfs(oldToNew, node, visited):
            if node in visited:
                return 
            # retreive a copy node 
            if node.val in oldToNew:
                copy = oldToNew[node.val]
            else:
                copy = Node(node.val)
                oldToNew[node.val] = copy
            visited.add(node) 
            # iterate current node's neighbors.
            for neighbor in node.neighbors:
                #NO! if neighbor is in visited it STILL needs to be appends to copy node's .neighbors[]
                # allow every neighbor to be operated on!

                # retreive a neighbor copy node
                if neighbor.val in oldToNew:
                    copy_nei = oldToNew[neighbor.val]
                else:
                    copy_nei = Node(neighbor.val)
                    oldToNew[neighbor.val] = copy_nei
                # append copy neighbor to copy node's .neighbors[] 
                copy.neighbors.append(copy_nei)
                # visited.add(copy_nei)
                if neighbor not in visited:
                    dfs(oldToNew, neighbor, visited)

        dfs(oldToNew, node, visited)
        return headNode



        
