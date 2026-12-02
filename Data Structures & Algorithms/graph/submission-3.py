class Graph:
    
    def __init__(self):
        self.adjList = {} 

    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adjList:
            self.adjList[src] = []
        if dst not in self.adjList:
            self.adjList[dst] = [] 
        self.adjList[src].append(dst)

    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adjList or dst not in self.adjList:
            return False
        del self.adjList[src][self.adjList[src].index(dst)]
        return True 
        

    def hasPathDFS(self, src: int, dst: int) -> bool:
        visited = set() 
        def dfs(node, target, adjList, visited):
            if node in visited:
                return 0
            if node == target:
                return 1
            visited.add(node)
            count=0
            for neighbor in adjList[node]:
                count += dfs(neighbor, target, adjList, visited)
            visited.remove(node)
            return count  
        if dfs(src, dst, self.adjList, visited) >= 1:
            return True 
        else:
            return False 
        

    def hasPath(self, src: int, dst: int) -> bool:
        # use BFS for TC:O(V+E) over DFS' TC:O(V^V)/O(N^V)
        visited = set() 
        queue = collections.deque() 
        visited.add(src)
        queue.append(src)
        while len(queue)>0:
            for i in range(len(queue)):
                currNode = queue.popleft()
                if currNode == dst: # if key==target
                    return True 
                for neighbor in self.adjList[currNode]:
                    visited.add(neighbor)
                    queue.append(neighbor)
        # if the target is never found:
        return False



