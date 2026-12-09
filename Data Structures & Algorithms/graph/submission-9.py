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
        visited = set()
        if src not in self.adjList or dst not in self.adjList:
            return False 
        def dfs(adjList, node, target, visited):
            if node not in adjList or node in visited:
                return False 
            if node==target:
                return True 
            visited.add(node)
            for neighbor in adjList[node]:
                if neighbor in adjList and neighbor not in visited:
                    if dfs(adjList, neighbor, target, visited): # if returns True
                        return True 
                    # else: repeat on a new neighbor 
            return False

        return dfs(self.adjList, src, dst, visited)

