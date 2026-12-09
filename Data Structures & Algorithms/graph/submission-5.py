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

    def hasPath(self, src: int, dst: int) -> bool:
        # use DFS
        visited = set()

        def dfs(node, target, adjList, visited):
            if node==target:
                return True 
            visited.add(node)
            for neighbor in self.adjList.get(node, []):
                if neighbor not in visited:
                    if dfs(neighbor, target, adjList, visited):
                        return True 
            return False 
        
        return dfs(src, dst, self.adjList, visited)

