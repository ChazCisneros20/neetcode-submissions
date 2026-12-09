class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if len(prerequisites)==0:
            return True 
        adjList={}
        for course, prereq in prerequisites:
            if course not in adjList:
                adjList[course] = [] 
            if prereq not in adjList:
                adjList[prereq] = []
            adjList[course].append(prereq)

        # we want to do DFS until we find a course with NO prereq. adjList[course] = [] 
        # this is the STOPPING POINT that tells us we are NOT in a LOOP path. 
        # and we need to return True on this 
        visited = set()
        macroVisited = set()
        def dfs(adjList, node, visited):
            if node in visited:
                return False
            if adjList[node]==[]:
                return True 
            visited.add(node)
            macroVisited.add(node)
            for neighbor in adjList[node]:
                if not dfs(adjList, neighbor, visited):
                    return False
            visited.remove(node)
            adjList[node] = [] #NEW!!! << MARK THIS NODE AS COMPLETED.  
            return True 

        for k,v in adjList.items():
            if k not in macroVisited:
                if not dfs(adjList, k, visited):
                    return False
        return True 

