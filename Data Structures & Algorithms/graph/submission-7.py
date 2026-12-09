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

    def hasPathBFS(self, src: int, dst: int) -> bool:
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
    def hasPath(self, src: int, dst: int) -> bool:
        visited = set() 
        if src not in self.adjList or dst not in self.adjList:
            return False 
        
        def dfs(node, target, adjList, visited):
            if node==target:
                return True
            if node in visited or node not in self.adjList:
                return False
            visited.add(node)
            for neighbor in adjList[node]:
                # if this neighbor is a valid node AND isn't marked visited
                if neighbor in adjList and neighbor not in visited:
                    # if it is returning True (a path has landed on target node), then return True up
                    if dfs(neighbor, target, adjList, visited):
                        return True
            # if NO neighbor was able to find a path to target node, then we have to return False 
            return False 


            

        return dfs(src, dst, self.adjList, visited)

                    

