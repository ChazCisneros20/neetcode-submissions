"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        cloneHash = {} 
        visited = set()
        queue = collections.deque()
        queue.append(node)
        visited.add(node)

        while len(queue)>0:
            for i in range(len(queue)):
                curr = queue.popleft()
                if curr in cloneHash:
                    # retreive deep copy node
                    copy = cloneHash[curr]
                else:
                    copy = Node(curr.val)
                    cloneHash[curr] = copy 
                for neighbor in curr.neighbors:
                    # if an og:clone pair already exists
                    if neighbor in cloneHash:
                        copy.neighbors.append(cloneHash[neighbor])
                    else:
                        neighbor_copy = Node(neighbor.val)
                        cloneHash[neighbor] = neighbor_copy
                        copy.neighbors.append(neighbor_copy)
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
                    
        return cloneHash[node] #returns our original head node's copy
