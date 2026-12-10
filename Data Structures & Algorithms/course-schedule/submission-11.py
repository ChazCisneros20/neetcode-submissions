class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # i only know the dfs method of this
        if prerequisites == []:
            return True  # constraints are prerequisities.length()>=0 and numCourses>=1.
        visited = set()
        macroVisited = set()
        adjList = {}
        for crs, prq, in prerequisites:
            if crs not in adjList:
                adjList[crs]=[]
            if prq not in adjList:
                adjList[prq]=[]
            adjList[crs].append(prq)

        def dfs(adjList, key, visited):
            if key in visited:
                return False
            if adjList[key]==[]:
                return True  
            
            visited.add(key)
            macroVisited.add(key) # <- stops us from visiting ths node again in main for key loop
            for neighbor in adjList[key]:  # one class can have n neighbors (prereqs) ([1,3],[1,4][1,7])
                if not dfs(adjList, neighbor, visited):
                    return False 
            visited.remove(key)
            adjList[key] = [] # if all neighbors' paths return True, we mark this node completely True[]
            return True # ^^ making curr node=[] stops revisiting confirmed safe nodes. O(V^V)->O(V+E)

        # perform Adjacency List DFS on all nodes. 
        # we will mark all visited in `macroVisited` to not revisit in loop.
        for key in adjList.keys():
            if key not in macroVisited:
                if not dfs(adjList, key, visited): # if dfs() finds any cycles, we return False
                    return False 
        return True 

        
        
        