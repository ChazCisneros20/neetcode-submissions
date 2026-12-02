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
        # use Adjacency List - BFS for O(V+E) over the O(V^V)/O(N^V) of DFS
        # assume src and dst are VALID
        queue = collections.deque()
        visited = set()
        queue.append(src)
        visited.add(src)

        while len(queue) > 0:
            for i in range(len(queue)):
                # returns a key, key:[...]
                currNode = queue.popleft() 
                if currNode==dst:
                    return True 
                for neighbor in self.adjList[currNode]:
                    queue.append(neighbor)
                    visited.add(neighbor)
        
        return False 


