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
        if src not in self.adjList:
            return False
        # use DFS
        visited = set()
        target = dst
        queue = collections.deque() 
        queue.append(src)
        visited.add(src)

        while len(queue)>0:
            for i in range(len(queue)):
                curr = queue.popleft()
                if curr==target:
                    return True 
                for neighbor in self.adjList[curr]:
                    if neighbor not in self.adjList or neighbor in visited:
                        continue
                    # else:
                    queue.append(neighbor)
                    visited.add(neighbor)
        return False 
                    

