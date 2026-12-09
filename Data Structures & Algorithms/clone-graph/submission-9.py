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
        visited = set()
        oldToNew = {}
        queue = collections.deque()
        headNodeCopy = Node(node.val)
        oldToNew[node.val] = headNodeCopy
        queue.append(node)
        visited.add(node)

        while len(queue) > 0:
            for i in range(len(queue)):
                node = queue.popleft()
                # retreive a copy node
                if node.val in oldToNew:
                    copy = oldToNew[node.val]
                else:
                    copy = Node(node.val)
                    oldToNew[node.val] = copy
                # copy all neighbors and append to copy node's .neighbors[] 
                for neighbor in node.neighbors:
                    if neighbor.val in oldToNew:
                        copy_nei = oldToNew[neighbor.val]
                    else:
                        copy_nei = Node(neighbor.val)
                        oldToNew[neighbor.val] = copy_nei
                    # append neighbor to copy node's .neighbors[]
                    copy.neighbors.append(copy_nei)
                    if neighbor not in visited:
                        queue.append(neighbor)
                        visited.add(neighbor)
        return headNodeCopy




    def cloneGraphDFS(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        visited = set()
        oldToNew = {}
        headNodeCopy = Node(node.val)
        oldToNew[node.val] = headNodeCopy 

        def dfs(oldToNew, node, visited):
            if node in visited:
                return 
            # retreive a copy of curr node
            if node.val in oldToNew:
                copy = oldToNew[node.val]
            else:
                copy = Node(node.val)
                oldToNew[node.val] = copy 
            # add current to visited()
            visited.add(node)
            for neighbor in node.neighbors:
                # retreive copy neighbor. visited neighbors still must be appended to copy's .neighbors[]
                if neighbor.val in oldToNew:
                    copy_nei = oldToNew[neighbor.val]
                else:
                    copy_nei = Node(neighbor.val)
                    oldToNew[neighbor.val] = copy_nei
                copy.neighbors.append(copy_nei)
                dfs(oldToNew, neighbor, visited)
            
        dfs(oldToNew, node, visited)
        return headNodeCopy 
